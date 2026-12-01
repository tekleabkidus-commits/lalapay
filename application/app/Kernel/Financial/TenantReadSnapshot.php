<?php

declare(strict_types=1);

namespace App\Kernel\Financial;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;

use Closure;
use Illuminate\Database\Connection;
use LogicException;
use PDO;

/** Coordinate owner reads on one primary connection for the lifetime of the current tenant binding. */
final readonly class TenantReadSnapshot
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    /**
     * @template T
     * @param Closure(Connection, TenantId): T $read
     * @return T
     */
    public function run(Closure $read): mixed
    {
        $tenant = $this->context->current();
        $pdo = $this->connection->getPdo();
        if ($this->connection->transactionLevel() !== 0 || $pdo->inTransaction()) {
            throw new LogicException('Tenant observation requires a fresh committed snapshot.');
        }
        if ($pdo->getAttribute(PDO::ATTR_ERRMODE) !== PDO::ERRMODE_EXCEPTION) {
            throw new LogicException('Tenant observation requires database errors to throw.');
        }

        $result = $this->connection->transaction(function () use ($read, $pdo, $tenant) {
            $this->context->assertBinding($tenant);
            $this->assertReadTransaction($pdo);
            $this->requireConsistentReads($pdo, $tenant);
            $this->context->assertBinding($tenant);
            // A reader could finish the transaction and start another on the same handle.
            // The original savepoint exists only while its snapshot is still active.
            $pdo->exec('SAVEPOINT lalapay_tenant_observation');
            $result = $read($this->connection, $tenant);
            $this->context->assertBinding($tenant);
            $this->assertReadTransaction($pdo);
            $pdo->exec('RELEASE SAVEPOINT lalapay_tenant_observation');
            return $result;
        });

        $this->context->assertBinding($tenant);
        return $result;
    }

    /** Require the caller's existing tenant-bound read snapshot before an owner contributes evidence to it. */
    public function assertActive(Connection $primary, TenantId $tenant): void
    {
        $this->context->assertBinding($tenant);
        if ($primary !== $this->connection) {
            throw new LogicException('Owner read requires its bound primary connection.');
        }
        $pdo = $primary->getPdo();
        if ($pdo->getAttribute(PDO::ATTR_ERRMODE) !== PDO::ERRMODE_EXCEPTION) {
            throw new LogicException('Tenant observation requires database errors to throw.');
        }
        $this->assertReadTransaction($pdo);
        $this->requireConsistentReads($pdo, $tenant);
        $this->context->assertBinding($tenant);
    }

    private function assertReadTransaction(PDO $pdo): void
    {
        if ($this->connection->getPdo() !== $pdo || !$pdo->inTransaction() || $this->connection->transactionLevel() !== 1) {
            throw new LogicException('Owner read requires the same active primary transaction.');
        }
    }

    private function requireConsistentReads(PDO $pdo, TenantId $binding): void
    {
        $driver = $pdo->getAttribute(PDO::ATTR_DRIVER_NAME);
        if ($driver === 'sqlite') {
            $readOnly = $pdo->query('PRAGMA query_only');
            $this->context->assertBinding($binding);
            $dirtyReads = $pdo->query('PRAGMA read_uncommitted');
            $this->context->assertBinding($binding);
            if ($readOnly !== false && in_array($readOnly->fetchColumn(), [1, '1'], true)
                && $dirtyReads !== false && in_array($dirtyReads->fetchColumn(), [0, '0'], true)) {
                return;
            }
        }
        if ($driver === 'pgsql') {
            $settings = $this->connection->selectOne(<<<'SQL'
                SELECT current_setting('transaction_isolation') AS isolation, current_setting('transaction_read_only') AS read_only
                SQL, [], false);
            if (in_array($settings?->isolation, ['repeatable read', 'serializable'], true) && $settings->read_only === 'on') {
                return;
            }
        }
        throw new LogicException('Tenant observation requires a read-only, consistent snapshot.');
    }
}
