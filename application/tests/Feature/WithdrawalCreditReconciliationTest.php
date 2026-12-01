<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Money;
use App\Modules\FloatLedger\Infrastructure\Repositories\WithdrawalCreditEffectReader;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalCreditAssessment as Assessment;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCreditReconciliation;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalPriorConfirmation;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

final class WithdrawalCreditReconciliationTest extends TestCase
{
    private OfflineProviderDatabase $db;
    private WithdrawalCreditReconciliation $review;
    private FinancialProviderIntent $intent;
    private Money $amount;

    protected function setUp(): void
    {
        $this->db = new OfflineProviderDatabase();
        $this->db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            CREATE TABLE public.withdrawal_requests (tenant_id INTEGER, id INTEGER, integration_id INTEGER, reference TEXT,
                player_ref_id INTEGER, status TEXT, amount TEXT, currency TEXT, finalized_at TEXT, provider_finality_ref TEXT,
                hold_disposition TEXT, payout_external_ref_id INTEGER, assignment_version INTEGER);
            CREATE TABLE public.withdrawal_assignments (tenant_id INTEGER, withdrawal_id INTEGER, agent_id INTEGER,
                assignment_version INTEGER, revoked_at TEXT);
            CREATE TABLE public.agent_float_ledger_entries (tenant_id INTEGER, id INTEGER, float_account_id INTEGER,
                provider_operation_id INTEGER, transaction_reference TEXT, entry_type TEXT, amount TEXT, currency TEXT, reversal_of INTEGER, transfer_id INTEGER, created_at TEXT);
            CREATE TABLE public.agent_float_accounts (tenant_id INTEGER, id INTEGER, agent_id INTEGER, currency TEXT);
            INSERT INTO public.withdrawal_requests VALUES
                (7,2,3,'WD-1',9,'CONFIRMED','90071992547409.93','ETB','2026-09-01T12:00:00Z','success-ref',NULL,5,2);
            INSERT INTO public.withdrawal_assignments VALUES (7,2,11,1,'2026-09-01T11:00:00Z'),(7,2,21,2,NULL);
            INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES (8,7,3,'confirmWithdrawal','WD-1','key','hash','SUCCESS','success-ref',1,'2026-09-01T11:59:00Z');
            INSERT INTO public.agent_float_accounts VALUES (7,4,21,'ETB');
            INSERT INTO public.agent_float_ledger_entries VALUES (7,88,4,8,'WD-1','WITHDRAWAL_CREDIT','90071992547409.93','ETB',NULL,NULL,'2026-09-01T12:00:00Z');
            PRAGMA query_only=ON;
            SQL);
        $this->review = new WithdrawalCreditReconciliation(
            $this->db->snapshot,
            new TenantProviderJournalReader($this->db->connection, $this->db->context),
            new WithdrawalCreditEffectReader($this->db->context),
        );
        $this->intent = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Confirm, 'WD-1', 'key', 'hash');
        $this->amount = Money::fromWire(['amount' => '90071992547409.93', 'currency' => 'ETB']);
    }

    private function assessment(): Assessment
    {
        return $this->review->inspect(2, 8, $this->intent, 9, $this->amount);
    }

    public function test_success_matches_only_the_ordinary_credit_on_the_current_assignment(): void
    {
        self::assertSame(Assessment::NormalCreditMatched, $this->assessment());
        $this->db->store("UPDATE public.withdrawal_requests SET hold_disposition='LIVE_CONFIRM_REJECTED'");
        self::assertSame(Assessment::NormalCreditMatched, $this->assessment());
        $wrong = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Confirm, 'WD-1', 'wrong', 'hash');
        self::assertSame(Assessment::Unavailable, $this->review->inspect(2, 8, $wrong, 9, $this->amount));
        self::assertSame(Assessment::ConflictingEvidence, $this->review->inspect(2, 8, $this->intent, 10, $this->amount));
        $this->db->context->clear();
        $this->db->context->bind(7);
        $this->expectException(InvalidArgumentException::class);
        $this->assessment();
    }

    public function test_late_success_preserves_existing_flow24_exception_effect_without_a_second_credit(): void
    {
        $this->db->store("UPDATE public.withdrawal_requests SET status='EXCEPTION_RESOLVED_CREDIT_AGENT', hold_disposition='LAPSED_OR_NOT_FOUND'");
        $this->db->store("UPDATE public.agent_float_ledger_entries SET entry_type='WITHDRAWAL_EXCEPTION_CREDIT', provider_operation_id=NULL");
        self::assertSame(Assessment::LateSuccessWithLapsedExceptionCredit, $this->assessment());

        $this->db->store("UPDATE public.withdrawal_requests SET hold_disposition='LIVE_CONFIRM_REJECTED'");
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
        $this->db->store('UPDATE public.agent_float_ledger_entries SET provider_operation_id=7');
        self::assertSame(Assessment::PriorFailureUnverified, $this->assessment());

        $this->db->store("INSERT INTO public.agent_float_ledger_entries VALUES
            (7,99,4,8,'WD-1','WITHDRAWAL_CREDIT','90071992547409.93','ETB',NULL,NULL,'2026-09-01T12:00:00Z')");
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
    }

    public function test_exception_credit_checks_the_exact_linked_failed_confirm_in_the_same_snapshot(): void
    {
        $this->db->store("UPDATE public.withdrawal_requests SET status='EXCEPTION_RESOLVED_CREDIT_AGENT', hold_disposition='LIVE_CONFIRM_REJECTED'");
        $this->db->store("UPDATE public.agent_float_ledger_entries SET entry_type='WITHDRAWAL_EXCEPTION_CREDIT', provider_operation_id=7");
        $this->db->store("INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES
            (7,7,3,'confirmWithdrawal','WD-1','prior-key','prior-hash','FAILED',NULL,1,'2026-09-01T11:00:00Z')");
        $prior = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Confirm, 'WD-1', 'prior-key', 'prior-hash');
        self::assertSame(Assessment::PriorFailureUnverified, $this->assessment());
        self::assertSame(Assessment::LateSuccessWithLinkedFailedConfirmation,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $prior)));
        self::assertSame(Assessment::ConflictingEvidence,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(6, $prior)));
        $wrong = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Confirm, 'WD-1', 'prior-key', 'wrong-hash');
        self::assertSame(Assessment::PriorFailureUnverified,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $wrong)));
        $this->db->store("UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:00:00.000001Z' WHERE id=7");
        self::assertSame(Assessment::ConflictingEvidence,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $prior)));
        $this->db->store("UPDATE public.provider_operations SET last_attempt_at='2026-09-01T07:00:00-05:00' WHERE id=7");
        self::assertSame(Assessment::LateSuccessWithLinkedFailedConfirmation,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $prior)));
        $this->db->store("UPDATE public.provider_operations SET idempotency_key='key' WHERE id=7");
        $duplicate = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Confirm, 'WD-1', 'key', 'prior-hash');
        self::assertSame(Assessment::ConflictingEvidence,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $duplicate)));
        $this->db->store("UPDATE public.provider_operations SET status='AMBIGUOUS', idempotency_key='prior-key' WHERE id=7");
        self::assertSame(Assessment::ConflictingEvidence,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $prior)));
    }

    public function test_provider_key_equality_is_scoped_and_earlier_intent_requires_the_current_binding(): void
    {
        $tenant = $this->db->tenant;
        self::assertTrue($this->intent->sharesIdempotencyKey(
            new FinancialProviderIntent($tenant, 3, FinancialAdapterMethod::Confirm, 'WD-2', 'key', 'different-hash')));
        self::assertFalse($this->intent->sharesIdempotencyKey(
            new FinancialProviderIntent($tenant, 4, FinancialAdapterMethod::Confirm, 'WD-1', 'key', 'hash')));
        self::assertFalse($this->intent->sharesIdempotencyKey(
            new FinancialProviderIntent($tenant, 3, FinancialAdapterMethod::Hold, 'WD-1', 'key', 'hash')));
        self::assertFalse($this->intent->sharesIdempotencyKey(new FinancialProviderIntent(
            \App\Kernel\Tenancy\TenantId::fromInt(8), 3, FinancialAdapterMethod::Confirm, 'WD-1', 'key', 'hash')));
        $foreign = new FinancialProviderIntent(
            \App\Kernel\Tenancy\TenantId::fromInt(7), 3, FinancialAdapterMethod::Confirm, 'WD-1', 'prior-key', 'prior-hash');
        $this->db->store("UPDATE public.withdrawal_requests SET status='EXCEPTION_RESOLVED_CREDIT_AGENT', hold_disposition='LIVE_CONFIRM_REJECTED'");
        self::assertSame(Assessment::ConflictingEvidence,
            $this->review->inspect(2, 8, $this->intent, 9, $this->amount, new WithdrawalPriorConfirmation(7, $foreign)));
    }

    #[DataProvider('inconsistentRows')]
    public function test_inconsistent_or_cross_scope_rows_never_verify(string $sql): void
    {
        $this->db->store($sql);
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
    }

    public static function inconsistentRows(): iterable
    {
        yield 'journal without credit' => ['DELETE FROM public.agent_float_ledger_entries'];
        yield 'credit without success' => ["UPDATE public.provider_operations SET status='AMBIGUOUS', provider_ref=NULL"];
        yield 'unattempted success' => ['UPDATE public.provider_operations SET attempt_count=0,last_attempt_at=NULL'];
        yield 'scope' => ["UPDATE public.agent_float_ledger_entries SET transaction_reference='WD-2'"];
        yield 'amount differs by one cent' => ["UPDATE public.agent_float_ledger_entries SET amount='90071992547409.92'"];
        yield 'negative credit' => ["UPDATE public.agent_float_ledger_entries SET amount='-90071992547409.93'"];
        yield 'old recipient funded' => ['UPDATE public.agent_float_accounts SET agent_id=11'];
        yield 'duplicate account for assigned recipient' => ["INSERT INTO public.agent_float_accounts VALUES (7,5,21,'ETB')"];
        yield 'known lapsed hold cannot receive a normal credit' => ["UPDATE public.withdrawal_requests SET hold_disposition='LAPSED_OR_NOT_FOUND'"];
        yield 'foreign account row' => ['UPDATE public.agent_float_accounts SET tenant_id=8'];
        yield 'foreign assignment' => ['UPDATE public.withdrawal_assignments SET tenant_id=8 WHERE assignment_version=2'];
        yield 'stale assignment version' => ['UPDATE public.withdrawal_requests SET assignment_version=1'];
        yield 'terminal moved apart from the admitted ledger event' => ["UPDATE public.withdrawal_requests SET finalized_at='2026-09-01T12:00:01Z'"];
        yield 'ledger event lacks timezone' => ["UPDATE public.agent_float_ledger_entries SET created_at='2026-09-01T12:00:00'"];
        yield 'terminal timestamp missing' => ['UPDATE public.withdrawal_requests SET finalized_at=NULL'];
        yield 'invalid payout identifier' => ['UPDATE public.withdrawal_requests SET payout_external_ref_id=NULL'];
        yield 'conflicting state' => ["UPDATE public.withdrawal_requests SET status='EXCEPTION_RESOLVED_UNPAID'"];
        yield 'mismatched provider finality' => ["UPDATE public.withdrawal_requests SET provider_finality_ref='unrelated'"];
        yield 'unrelated success journal link' => ['UPDATE public.agent_float_ledger_entries SET provider_operation_id=99'];
        yield 'exception entry consumes success journal' => ["UPDATE public.agent_float_ledger_entries SET entry_type='WITHDRAWAL_EXCEPTION_CREDIT'"];
    }
}
