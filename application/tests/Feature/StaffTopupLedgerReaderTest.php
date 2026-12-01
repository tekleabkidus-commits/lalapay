<?php

declare(strict_types=1);

namespace Tests\Feature;

use LogicException;
use InvalidArgumentException;
use DateTimeImmutable;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialEventTime;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupWriteSet;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupSealedReadback;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupPreviewFacts;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupIntentSeal;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAuditContext;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAttemptObservation;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAttemptOrigin;
use App\Kernel\Secrets\SecretValue;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Correlation\CorrelationId;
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
    private SQLiteConnection $primary;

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
            INSERT INTO public.agent_float_accounts VALUES (2, 11, 52, 'ETB', 2, '90071992547410.01'), (2, 12, 54, 'ETB', 0, '0.00');
            INSERT INTO public.agent_float_ledger_entries VALUES
                (2, 41, 11, 1, 'ADMIN_TOPUP', '90071992547410.00', 'ETB', '90071992547410.00', 'TENANT_USER', 71,
                 'Opening', 'earlier-correlation', '2026-12-01T05:00:00Z', NULL, NULL, NULL, NULL, NULL),
                (2, 42, 11, 2, 'ADMIN_TOPUP', '0.01', 'ETB', '90071992547410.01', 'TENANT_USER', 53,
                 'Funding confirmed', 'durable-correlation', '2026-12-01T05:01:00.123456Z', NULL, NULL, NULL, NULL,
                 '1A1312DA-829B-4728-8A37-2857679DD141');
            SQL);
        $this->context = new TenantContext();
        $this->context->bind(2);
        $this->primary = new SQLiteConnection($this->pdo);
        $this->reader = new StaffTopupLedgerReader($this->primary, $this->context);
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

    public function test_readback_or_first_preview_requires_attempt_and_scope_evidence(): void
    {
        $tenant = $this->context->current();
        $reference = new StaffOperationReference($tenant, self::UUID);
        $intent = $this->intentFor($reference, 1);
        $exercise = new StaffTopupExercise($this->context);
        $this->pdo->exec('PRAGMA query_only=ON');
        $snapshot = new TenantReadSnapshot($this->primary, $this->context);
        $ledger = $snapshot->run(fn ($db) => $this->reader->observeOnPrimary($db, $reference));
        self::assertTrue($ledger->claimVisible);
        self::assertNotNull($ledger->receipt);
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary, $exercise->prepare($intent, new StaffTopupAttemptObservation($intent, StaffTopupAttemptOrigin::Unresolved), $ledger));

        $key = new SecretValue(str_repeat('q', 32));
        $seal = StaffTopupIntentSeal::issue($intent, 42, 'durable-correlation', 'test-seal', $key);
        $evidence = new StaffTopupSealedReadback($intent, 42, 'durable-correlation', true, $seal, 'test-seal');
        self::assertSame(FinancialCommitDisposition::ReturnRecordedOutcome,
            $exercise->prepare($intent, new StaffTopupAttemptObservation($intent, StaffTopupAttemptOrigin::Unresolved), $ledger, readback: $evidence, key: $key));
        $changed = $this->intentFor($reference, 2);
        self::assertSame(FinancialCommitDisposition::RefuseConflictingIntent, $exercise->prepare(
            $changed, new StaffTopupAttemptObservation($changed, StaffTopupAttemptOrigin::Unresolved), $ledger, readback: $evidence, key: $key,
        ));

        $fresh = new StaffOperationReference($tenant, 'bed04f5b-6b5f-4dd3-a33e-6760ed6d0ee2');
        $noVisibleClaim = $this->reader->observe($fresh);
        self::assertFalse($noVisibleClaim->claimVisible);
        $freshIntent = $this->intentFor($fresh, 1, 12, 54);
        $zero = Money::ofMinor(0, Currency::ETB);
        $projection = $this->primary->selectOne(
            'SELECT ledger_balance, last_sequence FROM public.agent_float_accounts WHERE tenant_id = ? AND id = ?',
            [$tenant->value, $freshIntent->account->accountId], false,
        );
        self::assertNotNull($projection);
        self::assertSame(0, $projection->last_sequence);
        $at = new DateTimeImmutable('2026-12-01T10:00:00Z');
        $facts = new StaffTopupPreviewFacts(
            new StaffTopupAuditContext(CorrelationId::mint(), '192.0.2.20', 'synthetic'),
            new AccountFloatSnapshot($freshIntent->account, new FloatBalance(Money::of($projection->ledger_balance, Currency::ETB), $zero, $zero)),
            null, FinancialEventTime::fromDatabaseObservations($tenant, $at, $tenant, $at), 54, 'ACTIVE', 0,
        );
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->prepare($freshIntent, new StaffTopupAttemptObservation($freshIntent, StaffTopupAttemptOrigin::Unresolved), $noVisibleClaim, $facts));
        self::assertSame(FinancialCommitDisposition::ReturnRollbackFailure,
            $exercise->prepare($freshIntent, new StaffTopupAttemptObservation($freshIntent, StaffTopupAttemptOrigin::ConfirmedOtherRollback), $noVisibleClaim, $facts));
        foreach ([StaffTopupAttemptOrigin::NotSubmitted, StaffTopupAttemptOrigin::ConfirmedRetryableRollback] as $origin) {
            $result = $exercise->prepare($freshIntent, new StaffTopupAttemptObservation($freshIntent, $origin), $noVisibleClaim, $facts);
            self::assertInstanceOf(StaffTopupWriteSet::class, $result);
            self::assertSame('0.01', $result->append->amount->toString());
            self::assertSame(1, $result->append->sequence);
        }
        self::assertSame('2', (string) $this->pdo->query('SELECT COUNT(*) FROM public.agent_float_ledger_entries')->fetchColumn());

        $this->expectException(InvalidArgumentException::class);
        $outside = $this->intentFor($fresh, 2, 12, 54);
        $exercise->prepare($outside, new StaffTopupAttemptObservation($outside, StaffTopupAttemptOrigin::NotSubmitted), $noVisibleClaim, $facts);
    }

    public function test_an_unverified_reference_claim_never_looks_absent(): void
    {
        $this->pdo->exec("UPDATE public.agent_float_ledger_entries SET entry_type='ADMIN_DEDUCTION' WHERE id=42");
        $this->pdo->exec('PRAGMA query_only=ON');
        $ref = new StaffOperationReference($this->context->current(), self::UUID);
        $ledger = $this->reader->observe($ref);
        self::assertTrue($ledger->claimVisible);
        self::assertNull($ledger->receipt);
        $intent = $this->intentFor($ref, 1);
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary, (new StaffTopupExercise($this->context))->prepare(
            $intent, new StaffTopupAttemptObservation($intent, StaffTopupAttemptOrigin::NotSubmitted), $ledger,
        ));
    }

    public function test_rollback_witness_cannot_be_borrowed_for_a_different_reference(): void
    {
        $tenant = $this->context->current();
        $intent = $this->intentFor(new StaffOperationReference($tenant, 'bed04f5b-6b5f-4dd3-a33e-6760ed6d0ee2'), 1);
        $other = $this->intentFor(new StaffOperationReference($tenant, self::UUID), 1);
        $this->pdo->exec('PRAGMA query_only=ON');
        $ledger = $this->reader->observe($intent->reference);
        self::assertFalse($ledger->claimVisible);
        $this->expectException(InvalidArgumentException::class);
        (new StaffTopupExercise($this->context))->prepare(
            $intent, new StaffTopupAttemptObservation($other, StaffTopupAttemptOrigin::ConfirmedRetryableRollback), $ledger,
        );
    }

    public function test_stale_same_numeric_tenant_cannot_supply_rollback_or_intent_reference(): void
    {
        $stale = $this->context->current();
        $staleRef = new StaffOperationReference($stale, 'bed04f5b-6b5f-4dd3-a33e-6760ed6d0ee2');
        $old = $this->intentFor($staleRef, 1);
        $this->context->clear();
        $tenant = $this->context->bind($stale->value);
        $intent = $this->intentFor(new StaffOperationReference($tenant, $staleRef->uuid), 1);
        $this->pdo->exec('PRAGMA query_only=ON');
        $ledger = $this->reader->observe($intent->reference);
        $exercise = new StaffTopupExercise($this->context);

        foreach ([
            [$intent, $old],
            [new StaffTopupIntent($intent->account, 52, 53, $staleRef, $intent->movement, null), $intent],
        ] as [$request, $observed]) {
            try {
                $exercise->prepare($request, new StaffTopupAttemptObservation($observed, StaffTopupAttemptOrigin::ConfirmedRetryableRollback), $ledger);
                self::fail('A stale execution unit must never produce preview eligibility.');
            } catch (LogicException $exception) {
                self::assertSame('Tenant execution unit has ended.', $exception->getMessage());
            }
        }
    }

    public function test_borrowed_observation_rejects_an_unbound_connection(): void
    {
        $this->expectException(LogicException::class);
        $this->reader->observeOnPrimary(new SQLiteConnection($this->pdo), new StaffOperationReference($this->context->current(), self::UUID));
    }

    private function intentFor(StaffOperationReference $reference, int $minor, int $account = 11, int $agent = 52): StaffTopupIntent
    {
        return new StaffTopupIntent(new FloatAccountKey($reference->tenant, $account), $agent, 53, $reference,
            new StaffFloatMovement(LedgerEntryType::AdminTopup, Money::ofMinor($minor, Currency::ETB), 'Funding confirmed'), null);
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
