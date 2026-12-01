<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as M;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDisposition as D;
use DateTimeImmutable;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Withdrawal\OfflineWithdrawalDisposition as Fixture;

final class WithdrawalDispositionReconciliationTest extends TestCase
{
    public static function outcomes(): array
    {
        return [
            ['paid',D::ConfirmedCredit], ['claimed',D::PayoutClaimRecorded], ['recovery',D::ConfirmationRecovery],
            ['exception',D::ExceptionReview], ['lapsed-unpaid',D::LapsedExceptionUnpaidRecorded],
            ['cancelled-agent',D::CancelledWithAgentAttestation], ['refunded-agent',D::CancelledWithAgentAttestation],
            ['cancelled-player',D::CancelledBeforeProcessing], ['restoration',D::RestorationPending],
        ];
    }

    #[DataProvider('outcomes')]
    public function test_viewer_requires_its_bound_player_session_or_agent_and_current_observation_clock(string $scenario,D $expected): void
    {
        $f = new Fixture($scenario);
        self::assertSame($expected,$f->assess());
        self::assertSame($expected,$f->assess(null,21));
        self::assertSame(D::Unavailable,$f->assess(56));
        self::assertSame(D::Unavailable,$f->assess(null,22));
        self::assertSame(D::Unavailable,$f->assess(55,null,new DateTimeImmutable('2026-09-01T12:03:00Z')));
    }

    public function test_player_may_cancel_before_first_assignment_with_the_immutable_version_zero_reason(): void
    {
        $f = new Fixture('cancelled-unassigned-player');
        self::assertSame(D::CancelledBeforeProcessing,$f->assess());
        self::assertSame(D::Unavailable,$f->assess(null,21));
        $f->db->store('UPDATE public.withdrawal_reason_snapshots SET assignment_version=1');
        self::assertSame(D::Unavailable,$f->assess());
    }

    public static function liveExceptions(): array
    {
        return [['live-unpaid',D::LiveExceptionUnpaidAfterRelease], ['exception-restoration',D::ExceptionRestorationPending],
            ['exception-release-failed',D::ExceptionRestorationFailure]];
    }

    #[DataProvider('liveExceptions')]
    public function test_live_hold_stays_in_exception_review_until_original_confirmation_failure_and_the_release_are_corroborated(string $scenario,D $expected): void
    {
        $f = new Fixture($scenario);
        self::assertSame($expected,$f->assess());
        $f->db->store("UPDATE public.provider_operations SET payload_hash='wrong-original' WHERE id=13");
        self::assertSame(D::Unavailable,$f->assess());
    }

    public static function contradictions(): iterable
    {
        yield 'wrong originator' => ['paid',"UPDATE public.transaction_state_events SET actor_id=66 WHERE to_status='CREATED'"];
        yield 'hold initiated by staff' => ['paid',"UPDATE public.transaction_state_events SET cause='STAFF',actor_id=22 WHERE to_status='HOLD_PENDING'"];
        yield 'agent cannot route self' => ['paid',"UPDATE public.transaction_state_events SET cause='AGENT_ACTION',actor_id=21 WHERE to_status='AGENT_ASSIGNED'"];
        yield 'system cause cannot hide human ID' => ['paid',"UPDATE public.transaction_state_events SET actor_id=21 WHERE to_status='AGENT_ASSIGNED'"];
        yield 'staff did not produce provider-held balance' => ['paid',"UPDATE public.transaction_state_events SET cause='STAFF',actor_id=22 WHERE to_status='PLAYER_BALANCE_HELD'"];
        yield 'agent cannot finalize own release' => ['cancelled-agent',"UPDATE public.transaction_state_events SET cause='AGENT_ACTION',actor_id=21 WHERE to_status='CANCELLED'"];
        yield 'staff marker cannot substantiate normal credit' => ['paid',"UPDATE public.transaction_state_events SET cause='STAFF',actor_id=33 WHERE to_status='CONFIRMED'"];
        yield 'destination captured after Phase A' => ['paid',"UPDATE public.withdrawal_payout_destination_snapshots SET snapshotted_at='2026-09-01T12:01:00.000001Z'"];
        yield 'follow-up journal not created in originating phase' => ['cancelled-agent',"UPDATE public.provider_operations SET created_at='2026-09-01T12:04:59Z' WHERE id=12"];
        yield 'hold journal created after Phase A' => ['paid',"UPDATE public.provider_operations SET created_at='2026-09-01T12:01:01Z' WHERE id=11"];
        yield 'hold attempted before Phase A' => ['paid',"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:00:59.999999Z' WHERE id=11"];
        yield 'closed before journal success' => ['paid',"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:07:00.000001Z' WHERE id=12"];
        yield 'release before cancellation intent' => ['cancelled-agent',"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:04:59.999999Z' WHERE id=12"];
        yield 'hold ref belongs to different operation' => ['paid',"UPDATE public.provider_operations SET provider_ref='other' WHERE id=11"];
        yield 'hold has no pinned payload' => ['paid',"UPDATE public.provider_operations SET payload_hash='' WHERE id=11"];
        yield 'assignment history disagrees with assignment instant' => ['paid',"UPDATE public.withdrawal_assignments SET assigned_at='2026-09-01T12:02:59Z'"];
        yield 'wrong payout origin' => ['claimed',"UPDATE public.external_transaction_refs SET source_id=42"];
        yield 'duplicate payout registry owner' => ['claimed',"INSERT INTO public.external_transaction_refs SELECT 82,tenant_id,usage_type,source_id,outcome,created_at,updated_at FROM public.external_transaction_refs"];
        yield 'payout registered after claiming' => ['claimed',"UPDATE public.external_transaction_refs SET created_at='2026-09-01T12:05:01Z'"];
        yield 'paid outcome has active registry' => ['paid',"UPDATE public.external_transaction_refs SET outcome='ACTIVE'"];
        yield 'paid without exact ledger entry' => ['paid',"UPDATE public.agent_float_ledger_entries SET amount='10.02'"];
        yield 'hold has a foreign-linked debit' => ['paid',"INSERT INTO public.agent_float_ledger_entries VALUES (7,88,70,11,'other','DEPOSIT_DEBIT','-10.01','ETB',NULL,NULL,'2026-09-01T12:07:00Z')"];
        yield 'wrong direction confirmation' => ['paid',"UPDATE public.provider_operations SET operation_type='refundWithdrawal' WHERE id=12"];
        yield 'extra journal using another key or method' => ['refunded-agent',"INSERT INTO public.provider_operations SELECT 20,tenant_id,integration_id,'releaseWithdrawal',transaction_ref,'other-key',payload_hash,status,provider_ref,attempt_count,last_attempt_at,created_at FROM public.provider_operations WHERE id=12"];
        yield 'cancellable status cannot coexist with payout registry' => ['cancelled-agent',"INSERT INTO public.external_transaction_refs VALUES (81,7,'WITHDRAWAL_PAYOUT',41,'ACTIVE','2026-09-01T12:05:00Z','2026-09-01T12:05:00Z')"];
        yield 'cancellation with linked exception credit' => ['cancelled-agent',"INSERT INTO public.agent_float_ledger_entries VALUES(7,80,70,NULL,'".Fixture::REFERENCE."','WITHDRAWAL_EXCEPTION_CREDIT','10.01','ETB',NULL,NULL,'2026-09-01T12:07:00Z')"];
        yield 'refund without provider evidence' => ['refunded-agent',"UPDATE public.provider_operations SET status='AMBIGUOUS',provider_ref=NULL WHERE id=12"];
        yield 'wrong reason snapshot link' => ['cancelled-agent',"UPDATE public.withdrawal_assignments SET revoke_cause='CANCELLED:72'"];
        yield 'unpaid attestation absent on request' => ['cancelled-agent',"UPDATE public.withdrawal_requests SET agent_confirmed_unpaid=NULL"];
        yield 'unpaid attestation absent on reason' => ['cancelled-agent',"UPDATE public.withdrawal_reason_snapshots SET agent_confirmed_unpaid=0"];
        yield 'wrong reason actor' => ['cancelled-agent',"UPDATE public.withdrawal_reason_snapshots SET actor_id=22"];
        yield 'reason originally meant redirect' => ['cancelled-agent',"UPDATE public.withdrawal_reason_snapshots SET action='REDIRECT'"];
        foreach (['PLAYER_CANCELLED_SYSTEM','HOLD_HORIZON_SYSTEM','PROVIDER_HOLD_REVOKED_SYSTEM','ROUTING_EXHAUSTED','AGENT_UNAVAILABLE_SYSTEM'] as $reserved) {
            yield 'agent cannot borrow reserved reason '.$reserved => ['cancelled-agent',"UPDATE public.withdrawal_reason_snapshots SET code='".$reserved."'"];
        }
        yield 'protected identity must retain its original category and impact' => ['cancelled-agent',"UPDATE public.withdrawal_reason_snapshots SET code='INVALID_ACCOUNT_NUMBER',performance_impact='NEGATIVE'"];
        yield 'wrong protected player reason' => ['cancelled-player',"UPDATE public.withdrawal_reason_snapshots SET code='BANK_NOT_SUPPORTED'"];
        yield 'finality marker points elsewhere' => ['cancelled-player',"UPDATE public.withdrawal_requests SET provider_finality_ref='other'"];
        yield 'cancellation has active assignment' => ['cancelled-agent',"UPDATE public.withdrawal_assignments SET revoked_at=NULL,revoke_cause=NULL"];
        yield 'release pending but never attempted' => ['restoration',"UPDATE public.provider_operations SET status='PENDING',attempt_count=0,last_attempt_at=NULL WHERE id=12"];
        yield 'protected recovery already credited' => ['recovery',"INSERT INTO public.agent_float_ledger_entries VALUES(7,80,70,12,'other','WITHDRAWAL_CREDIT','10.01','ETB',NULL,NULL,'2026-09-01T12:07:00Z')"];
        yield 'exception without definitive failure' => ['exception',"UPDATE public.provider_operations SET status='AMBIGUOUS' WHERE id=12"];
        yield 'entry predates failed attempt' => ['exception',"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:07:01Z' WHERE id=12"];
        yield 'live hold cannot be marked lapsed/unpaid' => ['lapsed-unpaid',"UPDATE public.withdrawal_requests SET hold_disposition='LIVE_CONFIRM_REJECTED'"];
        yield 'live exception release precedes definitive failure' => ['live-unpaid',"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:05:00Z' WHERE id=12"];
        yield 'live exception never achieved release' => ['live-unpaid',"UPDATE public.provider_operations SET status='AMBIGUOUS',provider_ref=NULL WHERE id=12"];
        yield 'live exception wrong release artifact' => ['live-unpaid',"UPDATE public.withdrawal_requests SET provider_finality_ref='foreign'"];
        yield 'live exception cannot carry original confirm credit' => ['live-unpaid',"INSERT INTO public.agent_float_ledger_entries VALUES (7,33,70,13,'foreign','WITHDRAWAL_CREDIT','10.01','ETB',NULL,NULL,'2026-09-01T12:07:00Z')"];
        yield 'live exception original failure after entry' => ['exception-restoration',"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:07:00.000001Z' WHERE id=13"];
        yield 'unpaid exception lacks staff marker' => ['lapsed-unpaid',"UPDATE public.withdrawal_requests SET resolved_by_staff=0"];
        yield 'unpaid exception with successful registry' => ['lapsed-unpaid',"UPDATE public.external_transaction_refs SET outcome='SUCCESSFUL'"];
    }

    #[DataProvider('contradictions')]
    public function test_corrupt_or_contradictory_evidence_is_withheld(string $scenario,string $sql): void
    {
        $f = new Fixture($scenario);
        $f->db->store($sql);
        self::assertSame(D::Unavailable,$f->assess());
    }

    public function test_exact_pinned_operation_player_and_amount_still_required(): void
    {
        $f = new Fixture('paid');
        $tenant = $f->db->tenant;
        $other = new FinancialProviderIntent($tenant,3,M::Confirm,Fixture::REFERENCE,'another-key','pinned-payload');
        foreach ([[$f->intent,56,$f->amount],[$f->intent,57,Money::of('10.00',Currency::ETB)],[$other,57,$f->amount]] as [$intent,$player,$amount]) {
            self::assertSame(D::Unavailable,$f->db->snapshot->run(fn ($db,$t) => $f->reader->inspectOnPrimary(
                $db,$t,41,$player,$amount,12,$intent,new DateTimeImmutable('2026-09-01T12:08:00Z'),55,21)));
        }
        $f->db->context->clear();
        $f->db->context->bind(7);
        self::assertSame(D::Unavailable,$f->assess());
        $this->expectException(LogicException::class);
        $f->reader->inspectOnPrimary($f->db->connection,$tenant,41,57,$f->amount,12,$f->intent,new DateTimeImmutable());
    }
}
