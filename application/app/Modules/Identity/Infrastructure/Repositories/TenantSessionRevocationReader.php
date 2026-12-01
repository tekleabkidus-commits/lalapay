<?php

declare(strict_types=1);

namespace App\Modules\Identity\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Identity\Domain\ValueObjects\SessionBinding;
use App\Modules\Identity\Domain\ValueObjects\SessionRevocationState;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use Illuminate\Database\Connection;
use LogicException;
use PDO;
use PDOException;

/** Read a single staff session's stored revocation marker using its server-supplied reference. */
final readonly class TenantSessionRevocationReader
{
    public function __construct(private Connection $primary, private TenantContext $context) {}

    public function inspect(SessionBinding $expected): SessionRevocationState
    {
        $tenant = $this->context->current();
        if ($expected->realm !== UserRealm::Tenant || $expected->tenant !== $tenant) {
            return SessionRevocationState::ForeignBinding;
        }

        try {
            $snapshot = new TenantReadSnapshot($this->primary, $this->context);
            return $snapshot->run(fn (Connection $primary, TenantId $binding): SessionRevocationState =>
                $this->inspectOnPrimary($primary, $binding, $expected));
        } catch (PDOException|LogicException) {
            $this->context->assertBinding($tenant);
            return SessionRevocationState::Unavailable;
        }
    }

    /** Session projection for an owner-composed read; the enclosing reader owns the primary snapshot. */
    public function inspectOnPrimary(Connection $connection, TenantId $binding, SessionBinding $expected): SessionRevocationState
    {
        $this->context->assertBinding($binding);
        if ($connection !== $this->primary || $expected->tenant !== $binding || $expected->realm !== UserRealm::Tenant) {
            return SessionRevocationState::ForeignBinding;
        }
        if ($connection->transactionLevel() !== 1 || !$connection->getPdo()->inTransaction()) {
            return SessionRevocationState::Unavailable;
        }
        // user_sessions is realm-scoped; tenant_users owns the tenant-to-staff relationship.
        // Keep the stored reference away from Laravel's query-event payloads.
        $query = $connection->getPdo()->prepare(<<<'SQL'
            SELECT s.session_ref, CASE WHEN s.revoked_at IS NULL THEN 0 ELSE 1 END AS revoked
            FROM public.tenant_users u
            JOIN public.user_sessions s ON s.user_realm = 'TENANT' AND s.user_id = u.id
            WHERE u.tenant_id = ? AND u.id = ? AND s.session_ref = ?
            LIMIT 2
            SQL);
        $reference = $expected->storedReference();
        $query->execute([$binding->value, $expected->userId, $reference]);
        try {
            $row = $query->fetch(PDO::FETCH_ASSOC);
            if ($row === false) {
                return SessionRevocationState::Missing;
            }
            if ($query->fetch(PDO::FETCH_ASSOC) !== false || !is_string($row['session_ref'])
                || !hash_equals($reference, $row['session_ref'])) {
                return SessionRevocationState::Unavailable;
            }
            return match ($row['revoked']) {
                0, '0' => SessionRevocationState::NoRecordedRevocation,
                1, '1' => SessionRevocationState::Recorded,
                default => SessionRevocationState::Unavailable,
            };
        } finally {
            $query->closeCursor();
        }
    }
}
