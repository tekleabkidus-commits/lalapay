<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupIntent;
use App\Modules\FloatLedger\Application\Services\StaffTopupExercise;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitDisposition;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffFloatMovement;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupLedgerReceipt;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;
use App\Modules\FloatLedger\Infrastructure\Repositories\StaffTopupLedgerReader;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class StaffTopupLedgerReaderTest extends TestCase
{
    private const UUID = '1a1312da-829b-4728-8a37-2857679dd141';
    private PDO $pdo;
    private TenantContext $context;
    private StaffTopupLedgerReader $reader;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agent_float_accounts (tenant_id INTEGER, id INTEGER, agent_id INTEGER, currency TEXT,
                last_sequence INTEGER, ledger_balance TEXT);
            CREATE TABLE public.agent_float_ledger_entries (tenant_id INTEGER, id INTEGER, float_account_id INTEGER, sequence INTEGER,
                entry_type TEXT, amount TEXT, currency TEXT, balance_after TEXT, actor_type TEXT, actor_id INTEGER, reason TEXT,
                correlation_id TEXT, created_at TEXT, transaction_reference TEXT, transfer_id INTEGER, provider_operation_id INTEGER,
                reversal_of INTEGER, operation_reference TEXT);
            INSERT INTO public.agent_float_accounts VALUES (2, 11, 52, 'ETB', 2, '90071992547410.01');
            INSERT INTO public.agent_float_ledger_entries VALUES
                (2, 41, 11, 1, 'ADMIN_TOPUP', '90071992547410.00', 'ETB', '90071992547410.00', 'TENANT_USER', 71,
                 'Opening', 'earlier-correlation', '2026-12-01T05:00:00Z', NULL, NULL, NULL, NULL, NULL),
                (2, 42, 11, 2, 'ADMIN_TOPUP', '0.01', 'ETB', '90071992547410.01', 'TENANT_USER', 53,
                 'Funding confirmed', 'durable-correlation', '2026-12-01T05:01:00.123456Z', NULL, NULL, NULL, NULL,
                 '1A1312DA-829B-4728-8A37-2857679DD141');
            SQL);
        $this->context = new TenantContext();
        $this->context->bind(2);
        $this->reader = new StaffTopupLedgerReader(new SQLiteConnection($this->pdo), $this->context);
    }

    private function read(): ?StaffTopupLedgerReceipt
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        return $this->reader->inspect(new StaffOperationReference($this->context->current(), self::UUID));
    }

    public function test_reads_the_actual_tenant_bound_ledger_identity_and_exact_arithmetic(): void
    {
        $record = $this->read();
        self::assertNotNull($record);
        self::assertSame([42, 52, 53], [$record->entryId, $record->agentId, $record->staffId]);
        self::assertSame('Funding confirmed', $record->reason);
        self::assertSame('durable-correlation', $record->correlation);
        self::assertSame('123456', $record->postedAt->format('u'));
        self::assertSame('0.01', $record->entry->amount->toString());
        self::assertSame('90071992547410.00', $record->previous?->balanceAfter->toString());
        self::assertSame('90071992547410.01', $record->entry->balanceAfter->toString());
        $this->context->clear();
        $this->context->bind(3);
        self::assertNull($this->read());
    }

    public function test_exercise_only_resolves_a_complete_receipt_with_matching_ledger_and_side_effect_identities(): void
    {
        $ledger = $this->read();
        self::assertNotNull($ledger);
        $intent = new StaffTopupIntent($ledger->entry->account, 52, 53, $ledger->reference,
            new StaffFloatMovement(LedgerEntryType::AdminTopup, Money::ofMinor(1, Currency::ETB), 'Funding confirmed'), null);
        $exercise = new StaffTopupExercise($this->context);
        self::assertSame(FinancialCommitDisposition::ReturnRecordedOutcome,
            $exercise->resolveObservedLedger($intent, $ledger, $intent, 42, 'durable-correlation', true));
        $changed = new StaffTopupIntent($intent->account, 52, 53, $intent->reference, $intent->movement, 'other');
        self::assertSame(FinancialCommitDisposition::RefuseConflictingIntent,
            $exercise->resolveObservedLedger($changed, $ledger, $intent, 42, 'durable-correlation', true));
        $wrongActor = new StaffTopupIntent($intent->account, 52, 99, $intent->reference, $intent->movement, null);
        foreach ([[$wrongActor, 42, 'durable-correlation', true], [$intent, 41, 'durable-correlation', true],
            [$intent, 42, 'another-correlation', true], [$intent, 42, 'durable-correlation', false]] as $facts) {
            self::assertSame(FinancialCommitDisposition::ResolveOnPrimary, $exercise->resolveObservedLedger($intent, $ledger, ...$facts));
        }
    }

    public function test_a_later_posting_preserves_the_historical_balance(): void
    {
        $this->pdo->exec(<<<'SQL'
            INSERT INTO public.agent_float_ledger_entries SELECT tenant_id, 43, float_account_id, 3, entry_type,
                '1.00', currency, '90071992547411.01', actor_type, actor_id, reason, correlation_id,
                created_at, NULL, NULL, NULL, NULL, NULL FROM public.agent_float_ledger_entries WHERE id=42;
            UPDATE public.agent_float_accounts SET last_sequence=3, ledger_balance='90071992547411.01';
            SQL);
        self::assertSame('90071992547410.01', $this->read()?->entry->balanceAfter->toString());
    }

    public static function corruptions(): iterable
    {
        yield 'same UUID with different case' => ["UPDATE public.agent_float_ledger_entries SET operation_reference=lower('1A1312DA-829B-4728-8A37-2857679DD141') WHERE id=41"];
        yield 'unrelated finality' => ['UPDATE public.agent_float_ledger_entries SET provider_operation_id=90 WHERE id=42'];
        yield 'wrong actor' => ["UPDATE public.agent_float_ledger_entries SET actor_type='AGENT' WHERE id=42"];
        yield 'foreign account' => ['UPDATE public.agent_float_accounts SET tenant_id=4'];
        yield 'missing predecessor' => ['DELETE FROM public.agent_float_ledger_entries WHERE id=41'];
        yield 'duplicate predecessor' => ['INSERT INTO public.agent_float_ledger_entries SELECT * FROM public.agent_float_ledger_entries WHERE id=41'];
        yield 'duplicate sequence' => ['INSERT INTO public.agent_float_ledger_entries SELECT * FROM public.agent_float_ledger_entries WHERE id=42; UPDATE public.agent_float_ledger_entries SET operation_reference=NULL WHERE rowid=3'];
        yield 'malformed opening predecessor' => ["UPDATE public.agent_float_ledger_entries SET amount='0.01' WHERE id=41"];
        yield 'broken balance chain' => ["UPDATE public.agent_float_ledger_entries SET balance_after='1.00' WHERE id=41"];
        yield 'head disagrees with projection' => ["UPDATE public.agent_float_accounts SET ledger_balance='55.00'"];
        yield 'corrupt amount' => ["UPDATE public.agent_float_ledger_entries SET amount='0.001' WHERE id=42"];
        yield 'unbound timestamp' => ["UPDATE public.agent_float_ledger_entries SET created_at='2026-12-01' WHERE id=42"];
    }

    #[DataProvider('corruptions')]
    public function test_unproved_or_conflicting_ledger_claims_do_not_return_a_receipt(string $change): void
    {
        $this->pdo->exec($change);
        self::assertNull($this->read());
    }
}
