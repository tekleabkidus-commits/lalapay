<?php

declare(strict_types=1);

namespace Tests\Feature;

use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Migrations\MigrationRepositoryInterface;
use Illuminate\Database\Migrations\Migrator;
use Illuminate\Database\PostgresConnection;
use Illuminate\Filesystem\Filesystem;
use Illuminate\Support\Facades\DB;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use RuntimeException;
use Tests\TestCase;

final class FoundationMigrationExecutionTest extends TestCase
{
    /** @return array<string, array{string}> */
    public static function migrations(): array
    {
        return [
            'catalog and tenants' => ['2026_09_09_203701_expand_catalog_and_tenants'],
            'audit' => ['2026_09_09_203702_expand_audit_storage'],
            'state events' => ['2026_09_09_203703_expand_state_event_storage'],
            'outbox' => ['2026_09_09_203704_expand_outbox_storage'],
        ];
    }

    #[DataProvider('migrations')]
    public function test_failed_execution_stays_pending_and_zero_row_success_can_be_recorded_on_retry(string $name): void
    {
        // Laravel's real PostgreSQL connection and migrator, with no database or login.
        $pdo = $this->createMock(PDO::class);
        $pdo->expects(self::exactly(2))->method('beginTransaction')->willReturn(true);
        $pdo->method('inTransaction')->willReturn(true);
        $pdo->expects(self::once())->method('rollBack')->willReturn(true);
        $pdo->expects(self::once())->method('commit')->willReturn(true);
        $pdo->expects(self::exactly(2))->method('exec')
            ->with(file_get_contents(database_path("migrations/sql/{$name}.sql")))
            ->willReturn(false, 0);

        $connection = new PostgresConnection($pdo, 'synthetic', '', ['name' => 'synthetic']);
        $resolver = new ConnectionResolver(['synthetic' => $connection]);
        $resolver->setDefaultConnection('synthetic');
        DB::swap($connection);

        $repository = $this->createMock(MigrationRepositoryInterface::class);
        $applied = [];
        $repository->method('getRan')->willReturnCallback(static function () use (&$applied): array { return $applied; });
        $repository->method('getNextBatchNumber')->willReturn(1);
        $repository->expects(self::once())->method('log')->with($name, 1)
            ->willReturnCallback(static function (string $recorded) use (&$applied): void { $applied[] = $recorded; });
        $migrator = new Migrator($repository, $resolver, new Filesystem());
        $path = database_path("migrations/{$name}.php");
        $failure = null;
        try {
            $migrator->run([$path]);
        } catch (RuntimeException $error) {
            $failure = $error;
        }
        self::assertSame([], $applied, 'The failed migration was recorded as applied.');
        self::assertNotNull($failure);
        self::assertSame('Migration SQL execution failed.', $failure->getMessage());

        self::assertSame(0, $connection->transactionLevel());
        self::assertSame([$path], $migrator->run([$path]));
        self::assertSame([$name], $applied);
        self::assertSame([], $migrator->run([$path]));
        self::assertSame(0, $connection->transactionLevel());
    }
}
