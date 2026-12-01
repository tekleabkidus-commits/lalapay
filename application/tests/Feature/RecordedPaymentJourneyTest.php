<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Events\TimelineObservation;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedDepositTimelineReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\RecordedWithdrawalReasons;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalTimelineReader;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use App\Modules\Audit\Infrastructure\Repositories\RecordedPaymentEventReader;

final class RecordedPaymentJourneyTest extends TestCase
{
    private PDO $pdo;
    private TenantContext $tenant;
    private TenantReadSnapshot $snapshot;
    private RecordedPaymentEventReader $events;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.transaction_state_events
              (id INTEGER, tenant_id INTEGER, resource_type TEXT, resource_id INTEGER, from_status TEXT, to_status TEXT,
               assignment_version INTEGER, occurred_at TEXT, cause TEXT, actor_id INTEGER);
            CREATE TABLE public.deposit_requests (id INTEGER, tenant_id INTEGER, status TEXT, expiry_at TEXT);
            CREATE TABLE public.withdrawal_requests (id INTEGER, tenant_id INTEGER, status TEXT, provider_hold_ref TEXT,
              payout_external_ref_id INTEGER, provider_finality_ref TEXT, assignment_version INTEGER, redirect_count INTEGER, max_reassignments INTEGER, frozen_at TEXT, resolved_by_staff INTEGER, agent_confirmed_unpaid INTEGER);
            CREATE TABLE public.withdrawal_assignments (tenant_id INTEGER, withdrawal_id INTEGER, assignment_version INTEGER,
              agent_id INTEGER, assigned_at TEXT, revoked_at TEXT, revoke_cause TEXT);
            CREATE TABLE public.withdrawal_reason_snapshots (tenant_id INTEGER, withdrawal_id INTEGER, assignment_version INTEGER,
              code TEXT, version INTEGER, category TEXT, action TEXT, performance_impact TEXT, actor_type TEXT, actor_id INTEGER, agent_confirmed_unpaid INTEGER);
            SQL);
        $this->tenant = new TenantContext();
        $this->tenant->bind(7);
        $this->snapshot = new TenantReadSnapshot(new SQLiteConnection($this->pdo), $this->tenant);
        $this->events = new RecordedPaymentEventReader($this->tenant);
    }

    /** @param list<string> $states */
    private function record(string $kind, array $states): void
    {
        $event = $this->pdo->prepare('INSERT INTO public.transaction_state_events VALUES (?,7,?,41,?,?,?,?,?,?)');
        $previous = null;
        $version = 0;
        foreach ($states as $offset => $state) {
            if ($kind === 'WITHDRAWAL' && $state === 'AGENT_ASSIGNED') {
                ++$version;
            }
            $cause = match (true) {
                $previous === 'FROZEN_FOR_REVIEW' => 'STAFF',
                $state === 'FROZEN_FOR_REVIEW' => 'AGENT_BLOCKED',
                $state === 'PROCESSING' || ($state === 'PAYOUT_CLAIMED' && $previous === 'PROCESSING') => 'AGENT_ACTION',
                default => 'SYSTEM',
            };
            $actor = match ($cause) { 'AGENT_ACTION' => 10 + $version, 'STAFF' => 71, default => null };
            $event->execute([$offset + 1, $kind, $previous, $state, $version ?: null,
                '2026-12-01T12:00:00Z', $cause, $actor]);
            $previous = $state;
        }
        if ($kind === 'DEPOSIT') {
            $this->pdo->prepare('INSERT INTO public.deposit_requests VALUES (41,7,?,?)')
                ->execute([$previous, in_array('AGENT_ASSIGNED', $states, true) ? '2026-12-01T12:00:00Z' : null]);
            return;
        }
        $this->pdo->prepare('INSERT INTO public.withdrawal_requests VALUES (41,7,?,?,?,?,?,?,2,?,?,?)')
            ->execute([$previous, in_array('PLAYER_BALANCE_HELD', $states, true) ? 'local-hold' : null,
                in_array('PAYOUT_CLAIMED', $states, true) ? 17 : null,
                in_array($previous, ['CANCELLED','CONFIRMED'], true) ? 'final' : null, $version, max(0, $version - 1),
                $previous === 'FROZEN_FOR_REVIEW' ? '2026-12-01T12:00:00Z' : null,
                in_array('FROZEN_FOR_REVIEW', $states, true) && $previous !== 'FROZEN_FOR_REVIEW' ? 1 : 0, 1]);
        for ($v = 1; $v <= $version; ++$v) {
            $this->pdo->prepare('INSERT INTO public.withdrawal_assignments VALUES (7,41,?,?,?,?,NULL)')
                ->execute([$v, 10 + $v, '2026-12-01T11:00:00Z', $v < $version || $previous === 'CANCELLED' ? '2026-12-01T11:00:00Z' : null]);
        }
    }

    /** @return iterable<string,array{string,list<string>,string,TimelineObservation}> */
    public static function journeys(): iterable
    {
        $deposit = ['CREATED','AGENT_ASSIGNED','AWAITING_PAYMENT'];
        $pending = [...$deposit,'PAYMENT_SUBMITTED','PROVIDER_CREDIT_PENDING'];
        $withdrawal = ['CREATED','HOLD_PENDING','PLAYER_BALANCE_HELD'];
        $processing = [...$withdrawal,'AGENT_ASSIGNED','PROCESSING'];
        $payout = [...$processing,'PAYOUT_CLAIMED'];
        $redirect = [...$processing,'AGENT_ASSIGNED'];
        $good = TimelineObservation::Consistent;
        $bad = TimelineObservation::Inconsistent;
        yield 'deposit no eligible agent' => ['DEPOSIT',['CREATED','NO_AGENT_AVAILABLE'],'',$good];
        yield 'expiry at cutoff' => ['DEPOSIT',[...$deposit,'EXPIRED'],'',$good];
        yield 'premature expiry' => ['DEPOSIT',[...$deposit,'EXPIRED'],"UPDATE public.deposit_requests SET expiry_at='2026-12-01T12:00:00.000001Z'",$bad];
        yield 'submitted deposit skips expiry' => ['DEPOSIT',[...$deposit,'PAYMENT_SUBMITTED','EXPIRED'],'',$bad];
        yield 'permanent assignment rejects redirect' => ['DEPOSIT',[...$deposit,'AGENT_ASSIGNED'],'',$bad];
        yield 'payment not found' => ['DEPOSIT',[...$deposit,'PAYMENT_SUBMITTED','PAYMENT_NOT_FOUND'],'',$good];
        yield 'definitive provider failure' => ['DEPOSIT',[...$pending,'FAILED_PROVIDER'],'',$good];
        yield 'recovery to confirmed' => ['DEPOSIT',[...$pending,'RECOVERY_PENDING','CONFIRMED'],'',$good];
        yield 'no claim to posting with inconsistent stream' => ['DEPOSIT',[...$pending,'CONFIRMED'],"UPDATE public.transaction_state_events SET from_status='CREATED' WHERE to_status='CONFIRMED'",$bad];
        yield 'foreign stream is missing' => ['DEPOSIT',$pending,'UPDATE public.transaction_state_events SET tenant_id=8',TimelineObservation::Incomplete];
        yield 'other resource ID cannot complete history' => ['DEPOSIT',$pending,"UPDATE public.transaction_state_events SET resource_id=42 WHERE to_status='PROVIDER_CREDIT_PENDING'",$bad];
        yield 'other resource kind cannot complete history' => ['DEPOSIT',$pending,"UPDATE public.transaction_state_events SET resource_type='WITHDRAWAL' WHERE to_status='PROVIDER_CREDIT_PENDING'",$bad];
        yield 'foreign request is missing' => ['DEPOSIT',$pending,'UPDATE public.deposit_requests SET tenant_id=8',TimelineObservation::MissingRequest];
        yield 'hold failed before routing' => ['WITHDRAWAL',['CREATED','HOLD_PENDING','HOLD_FAILED'],'',$good];
        yield 'no routing under unproven hold' => ['WITHDRAWAL',['CREATED','HOLD_PENDING','AGENT_ASSIGNED'],'',$bad];
        yield 'player cancellation before assignment' => ['WITHDRAWAL',[...$withdrawal,'CANCEL_PENDING','CANCELLED'],"UPDATE public.transaction_state_events SET cause='PLAYER',actor_id=57 WHERE to_status='CANCEL_PENDING'",$good];
        yield 'player cancellation from processing rejected' => ['WITHDRAWAL',[...$processing,'CANCEL_PENDING'],"UPDATE public.transaction_state_events SET cause='PLAYER',actor_id=57 WHERE to_status='CANCEL_PENDING'",$bad];
        yield 'system redirect lacks originating unpaid actor evidence' => ['WITHDRAWAL',$redirect,'',TimelineObservation::Incomplete];
        yield 'redirect repeats original assignee' => ['WITHDRAWAL',$redirect,'UPDATE public.withdrawal_assignments SET agent_id=12',$bad];
        yield 'redirect with unrevoked predecessor' => ['WITHDRAWAL',$redirect,'UPDATE public.withdrawal_assignments SET revoked_at=NULL',$bad];
        yield 'wrong version on agent event' => ['WITHDRAWAL',$redirect,"UPDATE public.transaction_state_events SET assignment_version=2 WHERE to_status='PROCESSING'",$bad];
        yield 'success after recovery' => ['WITHDRAWAL',[...$payout,'PROVIDER_CONFIRM_PENDING','RECOVERY_PENDING','CONFIRMED'],'',$good];
        yield 'post-payout release prohibited' => ['WITHDRAWAL',[...$payout,'CANCEL_PENDING'],'',$bad];
        yield 'late redirect prohibited' => ['WITHDRAWAL',[...$payout,'AGENT_ASSIGNED'],'',$bad];
        yield 'frozen staff path with claim' => ['WITHDRAWAL',[...$processing,'FROZEN_FOR_REVIEW','PAYOUT_CLAIMED','CONFIRMED'],'',$good];
        yield 'post-payout live-hold reconfirm' => ['WITHDRAWAL',[...$payout,'EXCEPTION_REVIEW','CONFIRMED'],'',$good];
        yield 'post-payout unpaid resolution' => ['WITHDRAWAL',[...$payout,'EXCEPTION_REVIEW','EXCEPTION_RESOLVED_UNPAID'],'',$good];
        yield 'missing payout reference' => ['WITHDRAWAL',$payout,'UPDATE public.withdrawal_requests SET payout_external_ref_id=NULL',$bad];
        yield 'missing hold reference' => ['WITHDRAWAL',$withdrawal,"UPDATE public.withdrawal_requests SET provider_hold_ref=''",$bad];
        yield 'missing release marker' => ['WITHDRAWAL',[...$withdrawal,'CANCEL_PENDING','PROVIDER_RELEASE_PENDING','CANCELLED'],'UPDATE public.withdrawal_requests SET provider_finality_ref=NULL',$bad];
        yield 'player cannot claim payout' => ['WITHDRAWAL',$payout,"UPDATE public.transaction_state_events SET cause='PLAYER' WHERE to_status='PAYOUT_CLAIMED'",$bad];
        yield 'player cannot redirect' => ['WITHDRAWAL',$redirect,"UPDATE public.transaction_state_events SET cause='PLAYER' WHERE from_status='PROCESSING'",$bad];
        yield 'player cannot finalize a credit' => ['WITHDRAWAL',[...$payout,'CONFIRMED'],"UPDATE public.transaction_state_events SET cause='PLAYER' WHERE to_status='CONFIRMED'",$bad];
        yield 'player must revoke assignment on cancellation' => ['WITHDRAWAL',[...$withdrawal,'AGENT_ASSIGNED','CANCEL_PENDING'],"UPDATE public.transaction_state_events SET cause='PLAYER',actor_id=57 WHERE to_status='CANCEL_PENDING'",$bad];
        yield 'assigned player cancellation with revoked row' => ['WITHDRAWAL',[...$withdrawal,'AGENT_ASSIGNED','CANCEL_PENDING'],"UPDATE public.transaction_state_events SET cause='PLAYER',actor_id=57 WHERE to_status='CANCEL_PENDING'; UPDATE public.withdrawal_assignments SET revoked_at=assigned_at,revoke_cause='PLAYER_CANCELLED'; INSERT INTO public.withdrawal_reason_snapshots VALUES (7,41,1,'PLAYER_CANCELLED_SYSTEM',1,'PLAYER_DETAILS','CANCEL','NONE','PLAYER',57,NULL)",$good];
        $agentRedirect = "UPDATE public.transaction_state_events SET cause='AGENT_ACTION',actor_id=11 WHERE from_status='PROCESSING'; INSERT INTO public.withdrawal_reason_snapshots VALUES (7,41,1,'CUSTOM',2,'AGENT','REDIRECT','NONE','AGENT',11,1)";
        yield 'redirect uses original version and unpaid evidence' => ['WITHDRAWAL',$redirect,$agentRedirect,$good];
        yield 'unpaid attestation missing on request' => ['WITHDRAWAL',$redirect,$agentRedirect.'; UPDATE public.withdrawal_requests SET agent_confirmed_unpaid=NULL',$bad];
        yield 'reason actor differs from event' => ['WITHDRAWAL',$redirect,$agentRedirect."; UPDATE public.transaction_state_events SET actor_id=71 WHERE from_status='PROCESSING'",$bad];
        yield 'staff actor differs from reason' => ['WITHDRAWAL',$redirect,$agentRedirect."; UPDATE public.transaction_state_events SET cause='STAFF',actor_id=72 WHERE from_status='PROCESSING'; UPDATE public.withdrawal_reason_snapshots SET actor_type='STAFF',actor_id=71",$bad];
        yield 'unpaid attestation missing' => ['WITHDRAWAL',$redirect,$agentRedirect.'; UPDATE public.withdrawal_reason_snapshots SET agent_confirmed_unpaid=NULL',$bad];
        yield 'reason from wrong tenant' => ['WITHDRAWAL',$redirect,$agentRedirect.'; UPDATE public.withdrawal_reason_snapshots SET tenant_id=8',$bad];
        yield 'wrong prior agent' => ['WITHDRAWAL',$redirect,$agentRedirect.'; UPDATE public.withdrawal_reason_snapshots SET actor_id=12',$bad];
        yield 'wrong assignment version on reason' => ['WITHDRAWAL',$redirect,$agentRedirect.'; UPDATE public.withdrawal_reason_snapshots SET assignment_version=2',$bad];
        yield 'wrong action on reason' => ['WITHDRAWAL',$redirect,$agentRedirect."; UPDATE public.withdrawal_reason_snapshots SET action='CANCEL'",$bad];
        yield 'premature payout reference' => ['WITHDRAWAL',$processing,'UPDATE public.withdrawal_requests SET payout_external_ref_id=17',$bad];
        yield 'premature finality' => ['WITHDRAWAL',$processing,"UPDATE public.withdrawal_requests SET provider_finality_ref='premature'",$bad];
        yield 'player cannot mark deposit failed' => ['DEPOSIT',[...$pending,'FAILED_PROVIDER'],"UPDATE public.transaction_state_events SET cause='PLAYER' WHERE to_status='FAILED_PROVIDER'",$bad];
        yield 'claimed payout with revoked assignee' => ['WITHDRAWAL',$payout,'UPDATE public.withdrawal_assignments SET revoked_at=assigned_at',$bad];
        yield 'confirmed payout with revoked assignee' => ['WITHDRAWAL',[...$payout,'CONFIRMED'],'UPDATE public.withdrawal_assignments SET revoked_at=assigned_at',$bad];
        yield 'cancelled with active assignee' => ['WITHDRAWAL',[...$processing,'CANCEL_PENDING','PROVIDER_RELEASE_PENDING','CANCELLED'],'UPDATE public.withdrawal_assignments SET revoked_at=NULL',$bad];
        yield 'wrong actor claims payout' => ['WITHDRAWAL',$payout,"UPDATE public.transaction_state_events SET actor_id=42 WHERE to_status='PAYOUT_CLAIMED'",$bad];
        yield 'frozen record without freeze time' => ['WITHDRAWAL',[...$processing,'FROZEN_FOR_REVIEW'],'UPDATE public.withdrawal_requests SET frozen_at=NULL',$bad];
        yield 'unrecognized freeze cause' => ['WITHDRAWAL',[...$processing,'FROZEN_FOR_REVIEW'],"UPDATE public.transaction_state_events SET cause='SYSTEM' WHERE to_status='FROZEN_FOR_REVIEW'",$bad];
        yield 'frozen exit lacks staff marker' => ['WITHDRAWAL',[...$processing,'FROZEN_FOR_REVIEW','PAYOUT_CLAIMED'],'UPDATE public.withdrawal_requests SET resolved_by_staff=0',$bad];
        yield 'foreign assignments excluded' => ['WITHDRAWAL',$redirect,'UPDATE public.withdrawal_assignments SET tenant_id=8',$bad];
    }

    /** @param list<string> $states */
    #[DataProvider('journeys')]
    public function test_recorded_payment_journey(string $kind, array $states, string $change, TimelineObservation $expected): void
    {
        $this->record($kind, $states);
        if ($change !== '') {
            $this->pdo->exec($change);
        }
        $this->pdo->exec('PRAGMA query_only=ON');
        $reader = $kind === 'DEPOSIT' ? new RoutedDepositTimelineReader($this->snapshot, $this->events)
            : new WithdrawalTimelineReader($this->snapshot, $this->events, new RecordedWithdrawalReasons($this->tenant));
        self::assertSame($expected, $reader->inspect(41, 20));
        if ($expected === TimelineObservation::Consistent) {
            self::assertSame(TimelineObservation::Incomplete, $reader->inspect(41, 1));
        }
    }
}
