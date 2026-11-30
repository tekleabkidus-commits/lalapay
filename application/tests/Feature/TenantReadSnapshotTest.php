<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Financial\TenantReadSnapshot;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PDOException;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class TenantReadSnapshotTest extends TestCase
{
    public function test_a_replacement_transaction_cannot_return_a_verified_observation(): void
    {
        $connection = new SQLiteConnection(new PDO('sqlite::memory:'));
        $connection->getPdo()->exec('PRAGMA query_only = ON');
        $context = new TenantContext();
        $context->bind(5);
        $snapshot = new TenantReadSnapshot($connection, $context);

        try {
            $snapshot->run(static function (\Illuminate\Database\Connection $primary): int {
                $primary->commit();
                $primary->beginTransaction();
                return 42;
            });
            self::fail('Observation survived replacement of its transaction.');
        } catch (PDOException $error) {
            self::assertStringContainsString('savepoint', $error->getMessage());
        }
        self::assertFalse($connection->getPdo()->inTransaction());
        self::assertSame(0, $connection->transactionLevel());
        self::assertSame(42, $snapshot->run(static fn (): int => 42));
    }
}
