<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Money;
use App\Modules\Deposits\Domain\ValueObjects\RoutedCreditAssessment as Assessment;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedCreditReconciliation;
use App\Modules\FloatLedger\Infrastructure\Repositories\RoutedDepositDebitReader;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

final class RoutedCreditReconciliationTest extends TestCase
{
    private OfflineProviderDatabase $db;
    private RoutedCreditReconciliation $review;
    private FinancialProviderIntent $intent;
    private Money $credit;

    protected function setUp(): void
    {
        $this->db = new OfflineProviderDatabase();
        $this->db->installRoutedDepositSchema();
        $this->db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            INSERT INTO public.deposit_requests VALUES (7,2,3,'DP-1',9,'CONFIRMED','90071992547409.93','ETB','2026-09-01T12:00:00Z','success-ref',64);
            INSERT INTO public.deposit_assignments VALUES (7,2,21);
            INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES (8,7,3,'creditPlayer','DP-1','key','hash','SUCCESS','success-ref',1,'2026-09-01T11:59:00Z');
            INSERT INTO public.agent_float_accounts VALUES (7,4,21,'ETB');
            INSERT INTO public.float_holds VALUES (7,'DEPOSIT',2,4,'90071992547409.93','CONVERTED',88);
            INSERT INTO public.agent_float_ledger_entries VALUES (7,88,4,8,'DP-1','DEPOSIT_DEBIT','-90071992547409.93','ETB',NULL,NULL,'2026-09-01T12:00:00Z');
            PRAGMA query_only=ON;
            SQL);
        $this->review = new RoutedCreditReconciliation($this->db->snapshot, new TenantProviderJournalReader($this->db->connection, $this->db->context),
            new RoutedDepositDebitReader($this->db->context));
        $this->intent = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Credit, 'DP-1', 'key', 'hash');
        $this->credit = Money::fromWire(['amount'=>'90071992547409.93','currency'=>'ETB']);
    }

    private function assessment(): Assessment
    {
        return $this->review->inspect(2, 8, $this->intent, 9, $this->credit);
    }

    public function test_exact_finality_matches_only_the_persisted_operation_and_assigned_agent_debit(): void
    {
        self::assertSame(Assessment::MatchedPostedEffect, $this->assessment());
        $wrong = new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Credit, 'DP-1', 'different', 'hash');
        self::assertSame(Assessment::Unavailable, $this->review->inspect(2, 8, $wrong, 9, $this->credit));
        self::assertSame(Assessment::ConflictingEvidence, $this->review->inspect(2, 8, $this->intent, 10, $this->credit));
        $this->db->context->clear();
        $this->db->context->bind(7);
        $this->expectException(InvalidArgumentException::class);
        $this->assessment();
    }

    #[DataProvider('mismatches')]
    public function test_mismatched_or_absent_side_of_finality_coupling_never_verifies(string $mutation): void
    {
        $this->db->store($mutation);
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
    }

    public static function mismatches(): iterable
    {
        yield 'ledger event differs from finality' => ["UPDATE public.agent_float_ledger_entries SET created_at='2026-09-01T12:00:00.000001Z'"];
        yield 'ledger event has no offset' => ["UPDATE public.agent_float_ledger_entries SET created_at='2026-09-01T12:00:00'"];
        yield 'journal only' => ['DELETE FROM public.agent_float_ledger_entries'];
        yield 'ledger without success' => ["UPDATE public.provider_operations SET status='AMBIGUOUS', provider_ref=NULL"];
        yield 'entry belongs to another journal' => ['UPDATE public.agent_float_ledger_entries SET provider_operation_id=86'];
        yield 'other transaction consumes journal' => ["UPDATE public.agent_float_ledger_entries SET transaction_reference='DP-2'"];
        yield 'amount differs by a cent' => ["UPDATE public.agent_float_ledger_entries SET amount='-90071992547409.92'"];
        yield 'incorrect sign' => ["UPDATE public.agent_float_ledger_entries SET amount='90071992547409.93'"];
        yield 'foreign currency' => ["UPDATE public.agent_float_ledger_entries SET currency='USD'"];
        yield 'wrong stored confirmed amount' => ["UPDATE public.deposit_requests SET confirmed_amount='10.00'"];
        yield 'posted without terminal state' => ["UPDATE public.deposit_requests SET status='RECOVERY_PENDING'"];
        yield 'wrong provider finality reference' => ["UPDATE public.deposit_requests SET provider_finality_ref='unrelated'"];
        yield 'agent account mismatch' => ['UPDATE public.agent_float_accounts SET agent_id=22'];
        yield 'other source converts same entry' => ["INSERT INTO public.float_holds VALUES (7,'MANUAL_DEPOSIT',33,4,'0.01','CONVERTED',88)"];
        yield 'hold points at different posting' => ['UPDATE public.float_holds SET converted_ledger_entry_id=99'];
        yield 'duplicate entry' => ['INSERT INTO public.agent_float_ledger_entries SELECT * FROM public.agent_float_ledger_entries'];
        yield 'different agent tenant' => ['UPDATE public.deposit_assignments SET tenant_id=8'];
        yield 'foreign ledger' => ['UPDATE public.agent_float_ledger_entries SET tenant_id=8'];
        yield 'unattempted success' => ['UPDATE public.provider_operations SET attempt_count=0,last_attempt_at=NULL'];
    }

    public function test_ambiguous_preserves_hold_failed_releases_hold_and_neither_implies_a_debit(): void
    {
        $this->db->store('DELETE FROM public.agent_float_ledger_entries');
        $this->db->store("UPDATE public.float_holds SET status='ACTIVE',converted_ledger_entry_id=NULL");
        $this->db->store("UPDATE public.deposit_requests SET status='PROVIDER_CREDIT_PENDING',finalized_at=NULL,provider_finality_ref=NULL");
        $this->db->store("UPDATE public.provider_operations SET status='PENDING',provider_ref=NULL,attempt_count=0,last_attempt_at=NULL");
        self::assertSame(Assessment::AwaitingProvider, $this->assessment());
        $this->db->store('UPDATE public.deposit_requests SET confirmed_amount=NULL');
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
        $this->db->store("UPDATE public.deposit_requests SET confirmed_amount='90071992547409.93'");
        $this->db->store("UPDATE public.deposit_requests SET status='RECOVERY_PENDING'");
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
        $this->db->store("UPDATE public.provider_operations SET status='AMBIGUOUS',attempt_count=1,last_attempt_at='2026-09-01T11:59:00Z'");
        $this->db->store("UPDATE public.deposit_requests SET status='RECOVERY_PENDING'");
        self::assertSame(Assessment::AmbiguousWithActiveHold, $this->assessment());
        $this->db->store("UPDATE public.float_holds SET status='RELEASED'");
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
        $this->db->store("UPDATE public.provider_operations SET status='FAILED'");
        $this->db->store("UPDATE public.deposit_requests SET status='FAILED_PROVIDER',finalized_at='2026-09-01T12:02:00Z'");
        self::assertSame(Assessment::FailedWithReleasedHold, $this->assessment());
        $this->db->store('UPDATE public.deposit_requests SET confirmed_amount=NULL');
        self::assertSame(Assessment::ConflictingEvidence, $this->assessment());
    }
}
