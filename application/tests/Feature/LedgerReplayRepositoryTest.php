<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerReplayStatus;
use App\Modules\FloatLedger\Infrastructure\Repositories\LedgerReplayRepository;
use Illuminate\Database\SQLiteConnection;
use LogicException;
use PDO;
use PDOException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

/** SQLite stores decimals as TEXT here to preserve the exact NUMERIC strings returned by pdo_pgsql. */
#[RequiresPhpExtension('pdo_sqlite')]
final class LedgerReplayRepositoryTest extends TestCase
{
    private PDO $pdo;
    private TenantContext $context;
    private SQLiteConnection $db;
    private LedgerReplayRepository $replay;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agent_float_accounts (
                tenant_id INTEGER, id INTEGER, currency TEXT, ledger_balance TEXT, last_sequence,
                PRIMARY KEY (tenant_id, id)
            );
            CREATE TABLE public.agent_float_ledger_entries (
                tenant_id INTEGER, float_account_id INTEGER, sequence, entry_type TEXT,
                amount TEXT, balance_after TEXT, currency TEXT
            );
            SQL);
        $this->db = new SQLiteConnection($this->pdo);
        $this->context = new TenantContext();
        $this->context->bind(17);
        $this->replay = new LedgerReplayRepository($this->db, $this->context);
    }

    private function account(string $balance, int|string $last, int $tenant = 17, int $id = 4, string $currency = 'ETB'): void
    {
        $this->pdo->prepare('INSERT INTO public.agent_float_accounts VALUES (?, ?, ?, ?, ?)')
            ->execute([$tenant, $id, $currency, $balance, $last]);
    }

    private function entry(int|string|null $sequence, string $type, ?string $amount, ?string $after, int $tenant = 17,
        int $id = 4, string $currency = 'ETB'): void
    {
        // The source bigint column has numeric ordering. Keep deliberately malformed TEXT values for rejection cases.
        $insert = $this->pdo->prepare('INSERT INTO public.agent_float_ledger_entries VALUES (?, ?, ?, ?, ?, ?, ?)');
        $insert->bindValue(1, $tenant, PDO::PARAM_INT);
        $insert->bindValue(2, $id, PDO::PARAM_INT);
        $insert->bindValue(3, $sequence, is_int($sequence) ? PDO::PARAM_INT : ($sequence === null ? PDO::PARAM_NULL : PDO::PARAM_STR));
        $insert->bindValue(4, $type);
        $insert->bindValue(5, $amount);
        $insert->bindValue(6, $after);
        $insert->bindValue(7, $currency);
        $insert->execute();
    }

    public function test_read_only_full_replay_is_exact_and_bound_to_tenant_and_account(): void
    {
        $this->account('90071992547409.92', 2);
        $this->entry(2, 'ADMIN_DEDUCTION', '-0.01', '90071992547409.92');
        $this->entry(1, 'ADMIN_TOPUP', '90071992547409.93', '90071992547409.93');
        $this->account('0.00', 0, 28);
        $this->entry(2, 'ADMIN_TOPUP', '300.00', '300.00', 28);
        $this->account('0.00', 0, 17, 5);
        $this->entry(1, 'BROKEN', '0.00', '0.00', 17, 5);
        $this->pdo->exec('PRAGMA query_only = ON');

        self::assertSame(LedgerReplayStatus::Verified, $this->replay->inspect(4, 2));
        self::assertSame(LedgerReplayStatus::Incomplete, $this->replay->inspect(4, 1));
        self::assertSame(LedgerReplayStatus::Inconsistent, $this->replay->inspect(5, 2));
        $this->context->clear();
        $this->context->bind(28);
        self::assertSame(LedgerReplayStatus::Inconsistent, $this->replay->inspect(4, 2));
        self::assertSame(LedgerReplayStatus::MissingAccount, $this->replay->inspect(5, 2));
    }

    public function test_missing_empty_and_nonempty_projection_with_no_ledger_are_distinct(): void
    {
        $this->account('0.00', 0);
        $this->account('0.00', 1, 17, 5);
        $this->account('1.00', 0, 17, 6);
        $this->account('0.00', 0, 28, 7);
        self::assertSame(LedgerReplayStatus::Empty, $this->replay->inspect(4, 1));
        self::assertSame(LedgerReplayStatus::Inconsistent, $this->replay->inspect(5, 1));
        self::assertSame(LedgerReplayStatus::Inconsistent, $this->replay->inspect(6, 1));
        self::assertSame(LedgerReplayStatus::MissingAccount, $this->replay->inspect(7, 1));
    }

    public static function corruptHistory(): array
    {
        $first = [1, 'ADMIN_TOPUP', '10.00', '10.00'];
        $second = [2, 'ADMIN_DEDUCTION', '-1.00', '9.00'];
        return [
            'projection balance mismatch' => ['9.01', 2, [$first, $second]],
            'projection sequence too high' => ['9.00', 3, [$first, $second]],
            'projection sequence too low' => ['9.00', 1, [$first, $second]],
            'duplicate sequence' => ['10.00', 2, [$first, $first]],
            'sequence gap' => ['9.00', 3, [$first, [3, ...array_slice($second, 1)]]],
            'missing opening row' => ['9.00', 2, [$second]],
            'wrong opening amount' => ['10.00', 1, [[1, 'ADMIN_TOPUP', '11.00', '10.00']]],
            'wrong running balance despite matching final projection' => ['8.00', 2, [$first, [2, 'ADMIN_DEDUCTION', '-1.00', '8.00']]],
            'invalid sign' => ['10.00', 1, [[1, 'ADMIN_DEDUCTION', '10.00', '10.00']]],
            'unknown type' => ['10.00', 1, [[1, 'OTHER', '10.00', '10.00']]],
            'foreign entry currency' => ['10.00', 1, [[...$first, 17, 4, 'USD']]],
            'disabled account currency' => ['0.00', 0, [], 'USD'],
            'malformed projection decimal' => ['0.009', 0, []],
            'noninteger account cursor' => ['0.00', '0.1', []],
            'negative account cursor' => ['0.00', '-1', []],
            'oversize sequence' => ['10.00', 1, [['9223372036854775808', ...array_slice($first, 1)]]],
            'null entry sequence' => ['0.00', 0, [[null, ...array_slice($first, 1)]]],
            'null amount' => ['10.00', 1, [[1, 'ADMIN_TOPUP', null, '10.00']]],
            'overscale entry amount' => ['10.00', 1, [[1, 'ADMIN_TOPUP', '10.001', '10.00']]],
            'overflow adding two valid amounts' => ['0.00', 2, [[1, 'ADMIN_TOPUP', '9999999999999999.99', '9999999999999999.99'], [2, 'ADMIN_TOPUP', '0.01', '0.00']]],
        ];
    }

    #[DataProvider('corruptHistory')]
    public function test_damaged_rows_cannot_confirm_projection(string $balance, int|string $last, array $entries, string $currency = 'ETB'): void
    {
        $this->account($balance, $last, currency: $currency);
        foreach ($entries as $entry) {
            $this->entry(...$entry);
        }
        self::assertSame(LedgerReplayStatus::Inconsistent, $this->replay->inspect(4, 5));
    }

    public function test_lookahead_catches_a_trailing_row_at_the_expected_end(): void
    {
        $this->account('3.00', 1);
        $this->entry(1, 'ADMIN_TOPUP', '3.00', '3.00');
        $this->entry(2, 'ADMIN_TOPUP', '2.00', '5.00');
        self::assertSame(LedgerReplayStatus::Inconsistent, $this->replay->inspect(4, 1));
    }

    public function test_execution_binding_is_checked_even_if_same_tenant_is_rebound_during_fetch(): void
    {
        $this->account('0.00', 0);
        $this->pdo->exec(<<<'SQL'
            ALTER TABLE public.agent_float_accounts RENAME TO fixture_accounts;
            CREATE VIEW public.agent_float_accounts AS
            SELECT tenant_id, id, currency, rebind_tenant(ledger_balance) AS ledger_balance, last_sequence
            FROM fixture_accounts;
            SQL);
        $this->pdo->sqliteCreateFunction('rebind_tenant', function (string $balance): string {
            $this->context->clear();
            $this->context->bind(17);
            return $balance;
        });
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('execution unit has ended');
        $this->replay->inspect(4, 1);
    }

    public function test_missing_context_is_rejected_before_storage_access(): void
    {
        $this->context->clear();
        $this->pdo->exec('DROP TABLE public.agent_float_accounts');
        $this->expectException(MissingTenantContextException::class);
        $this->replay->inspect(4, 1);
    }

    public function test_verified_describes_arithmetic_including_a_reversal_without_loading_its_provenance(): void
    {
        $this->account('0.00', 2);
        $this->entry(1, 'ADMIN_TOPUP', '5.00', '5.00');
        $this->entry(2, 'REVERSAL', '-5.00', '0.00');
        self::assertSame(LedgerReplayStatus::Verified, $this->replay->inspect(4, 2));
    }

    public function test_driver_errors_cannot_be_reported_as_end_of_stream_in_silent_mode(): void
    {
        $this->pdo->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_SILENT);
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('PDO exception mode');
        $this->replay->inspect(4, 1);
    }

    public function test_database_failure_propagates(): void
    {
        $this->pdo->exec('DROP TABLE public.agent_float_ledger_entries');
        $this->expectException(PDOException::class);
        $this->replay->inspect(4, 1);
    }

    public function test_transaction_started_on_the_physical_connection_cannot_confirm_uncommitted_entries(): void
    {
        $this->pdo->beginTransaction();
        $this->account('1.00', 1);
        $this->entry(1, 'ADMIN_TOPUP', '1.00', '1.00');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('outside a transaction');
        $this->replay->inspect(4, 1);
    }
}
