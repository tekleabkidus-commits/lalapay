<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Events\TimelineObservation;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\WithdrawalCreditReader;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use App\Modules\ProviderIntegrations\Application\Contracts\WithdrawalJournalReader;
use App\Modules\WithdrawalReasons\Application\Contracts\UsedWithdrawalReasons;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDisposition as D;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDispositionReader;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalCreditAssessment;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalPriorConfirmation;
use Closure;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use stdClass;
use UnexpectedValueException;

/** Join the original intent to its recorded timeline, payout or reason snapshot, hold, follow-up journal and float evidence. */
final readonly class WithdrawalDispositionReconciliation implements WithdrawalDispositionReader
{
    /** @param Closure(Connection,TenantId,int,?int,string,?DateTimeImmutable,?DateTimeImmutable):bool $registry
     * Receives the expected payout registry identity, outcome and owning transition instants. */
    public function __construct(private TenantReadSnapshot $snapshot, private WithdrawalTimelineReader $timeline,
        private WithdrawalCreditReconciliation $credits, private WithdrawalJournalReader $journals,
        private WithdrawalCreditReader $funds, private UsedWithdrawalReasons $reasons, private Closure $registry) {}

    public function inspectOnPrimary(Connection $db, TenantId $tenant, int $withdrawalId, int $playerRefId, Money $amount,
        int $journalId, JournalIntent $intent, DateTimeImmutable $asOf, ?int $checkoutSessionId = null, ?int $agentId = null,
        ?WithdrawalPriorConfirmation $prior = null): D
    {
        $this->snapshot->assertActive($db, $tenant);
        if ($tenant !== $intent->tenantBinding() || min($withdrawalId,$playerRefId,$journalId,$checkoutSessionId ?? 1,$agentId ?? 1) < 1
            || !$amount->isPositive()) {
            return D::Unavailable;
        }
        $rows = $db->select(<<<'SQL'
            SELECT w.reference,w.status,w.amount,w.currency,w.created_at,w.updated_at,w.finalized_at,w.checkout_session_id,
                w.assignment_version,w.provider_hold_ref,w.provider_finality_ref,w.hold_disposition,w.payout_external_ref_id,
                w.agent_confirmed_unpaid,w.payment_method_id,w.resolved_by_staff,a.agent_id,a.assigned_at,a.revoked_at,a.revoke_cause,
                s.payment_method_id AS original_method,s.snapshotted_at
            FROM public.withdrawal_requests w
            LEFT JOIN public.withdrawal_assignments a ON a.tenant_id=w.tenant_id AND a.withdrawal_id=w.id AND a.assignment_version=w.assignment_version
            LEFT JOIN public.withdrawal_payout_destination_snapshots s ON s.tenant_id=w.tenant_id AND s.withdrawal_id=w.id
            WHERE w.tenant_id=? AND w.id=? AND w.player_ref_id=? AND w.integration_id=? LIMIT 2
            SQL, [$tenant->value,$withdrawalId,$playerRefId,$intent->integration()], false);
        $r = count($rows) === 1 ? $rows[0] : null;
        if (!$r || !is_string($r->reference) || !$intent->hasTransactionReference($r->reference)
            || ($checkoutSessionId !== null && (string) $r->checkout_session_id !== (string) $checkoutSessionId)
            || ($agentId !== null && (string) $r->agent_id !== (string) $agentId)
            || !is_string($r->provider_hold_ref) || trim($r->provider_hold_ref) === ''
            || !self::id($r->payment_method_id) || (string) $r->original_method !== (string) $r->payment_method_id) {
            return D::Unavailable;
        }
        $created = StoredInstant::tryParse($r->created_at);
        $updated = StoredInstant::tryParse($r->updated_at);
        $final = StoredInstant::tryParse($r->finalized_at);
        $destinationAt = StoredInstant::tryParse($r->snapshotted_at);
        $terminal = in_array($r->status,['CONFIRMED','CANCELLED','EXCEPTION_RESOLVED_UNPAID'],true);
        if (!$created || !$updated || !$destinationAt || $created > $destinationAt || $updated > $asOf || $updated < $destinationAt
            || ($terminal ? $final === null || $final > $updated : $r->finalized_at !== null) || (!$terminal && $r->provider_finality_ref !== null)
            || ($r->provider_finality_ref !== null && !is_string($r->provider_finality_ref))) {
            return D::Unavailable;
        }
        try {
            if (!Money::fromWire(['amount'=>$r->amount,'currency'=>$r->currency])->equals($amount)) {
                return D::Unavailable;
            }
            $events = [];
            $previous = null;
            $witness = static function (stdClass $e,DateTimeImmutable $at) use (&$events,&$previous,$created,$updated,$final,$playerRefId): bool {
                if ($at < $created || $at > $updated || ($previous !== null && $at < $previous)
                    || $e->from_status === 'FROZEN_FOR_REVIEW') {
                    // Staff exits require independent approval and evidence. Keep these outside this ordinary actor projection.
                    return false;
                }
                $previous = $at;
                $events[$e->to_status] = [$e,$at];
                $system = $e->cause === 'SYSTEM' && $e->actor_id === null;
                $providerFinality = $system || ($e->cause === 'PROVIDER' && $e->actor_id === null);
                if (in_array($e->to_status, ['PLAYER_BALANCE_HELD','PROVIDER_CONFIRM_PENDING','PROVIDER_RELEASE_PENDING',
                    'RECOVERY_PENDING','CONFIRMED','CANCELLED'], true) && !$providerFinality) {
                    return false;
                }
                return match ($e->to_status) {
                    'CREATED' => $at == $created && $e->cause === 'PLAYER' && (string) $e->actor_id === (string) $playerRefId,
                    'HOLD_PENDING' => $system,
                    'AGENT_ASSIGNED' => $e->from_status !== 'PLAYER_BALANCE_HELD' || $system,
                    'EXCEPTION_REVIEW' => $providerFinality || ($e->cause === 'STAFF' && self::id($e->actor_id) !== null),
                    'CONFIRMED','CANCELLED','EXCEPTION_RESOLVED_UNPAID' => $at == $final,
                    default => true,
                };
            };
            if ($this->timeline->inspectOnPrimary($db,$tenant,$withdrawalId,64,$witness) !== TimelineObservation::Consistent) {
                return D::Unavailable;
            }
            $heldAt = $events['PLAYER_BALANCE_HELD'][1] ?? null;
            $holdPending = $events['HOLD_PENDING'][1] ?? null;
            if ($r->status === 'PLAYER_BALANCE_HELD') {
                if ($prior !== null || $agentId !== null || $r->payout_external_ref_id !== null || $r->agent_confirmed_unpaid !== null
                    || $r->hold_disposition !== null || !in_array($r->resolved_by_staff,[false,0,'0','f'],true)
                    || (string) $r->assignment_version !== '0' || !$heldAt || !$holdPending || $destinationAt > $holdPending
                    || !$this->journals->initialHoldMatches($db,$tenant,$journalId,$intent,$r->reference,$r->provider_hold_ref,$created,$holdPending,$heldAt)
                    || !(($this->registry)($db,$tenant,$withdrawalId,null,'ABSENT',null,null))
                    || !$this->funds->untouched($db,$tenant,$r->reference,$journalId,$journalId)) {
                    return D::Unavailable;
                }
                $rows = $db->select('SELECT hold_expires_at FROM public.withdrawal_requests WHERE tenant_id=? AND id=? LIMIT 2',
                    [$tenant->value,$withdrawalId],false);
                $horizon = count($rows) === 1 ? $rows[0]->hold_expires_at : '';
                return $horizon === null || (StoredInstant::tryParse($horizon) > $asOf) ? D::HeldAwaitingAssignment : D::Unavailable;
            }
            $path = $this->journals->withdrawalPath($db,$tenant,$journalId,$intent,$r->reference,$r->provider_hold_ref,$r->provider_finality_ref,$prior?->journalId,$prior?->intent);
            if (!$path) {
                return D::Unavailable;
            }
            $origin = $events[$path->restoration && $prior === null ? 'CANCEL_PENDING' : 'PAYOUT_CLAIMED'] ?? null;
            $attempt = $path->operation->lastAttemptAt();
            $lastAssignment = $events['AGENT_ASSIGNED'][1] ?? null;
            if (!$heldAt || !$holdPending || $destinationAt > $holdPending || $path->holdAttemptAt < $holdPending || $path->holdAttemptAt > $heldAt || !$origin
                || $path->holdCreatedAt < $created || $path->holdCreatedAt > $holdPending
                || ($prior === null && $path->operationCreatedAt != $origin[1])
                || $path->operationCreatedAt > ($attempt ?? $asOf)
                || ($lastAssignment !== null && StoredInstant::tryParse($r->assigned_at) != $lastAssignment)
                || ($attempt !== null && ($attempt < $origin[1] || $attempt > ($final ?? $asOf)))) {
                return D::Unavailable;
            }
            if ($prior !== null) {
                $entry = $events['EXCEPTION_REVIEW'][1] ?? null;
                $payoutId = self::id($r->payout_external_ref_id);
                if (!$path->restoration || !$entry || !$payoutId || $origin[0]->from_status !== 'PROCESSING'
                    || $path->priorCreatedAt != $origin[1] || $path->operationCreatedAt < $entry
                    || $path->priorFailureAt === null || $path->priorFailureAt < $origin[1] || $path->priorFailureAt > $entry
                    || $r->hold_disposition !== 'LIVE_CONFIRM_REJECTED' || ($attempt !== null && $attempt < $entry)
                    || !in_array($r->status,['EXCEPTION_REVIEW','EXCEPTION_RESOLVED_UNPAID'],true)
                    || !($this->registry)($db,$tenant,$withdrawalId,$payoutId,$terminal ? 'TERMINAL_FAILED' : 'ACTIVE',$origin[1],$final)
                    || !$this->funds->untouched($db,$tenant,$r->reference,$path->holdId,$journalId)
                    || !$this->funds->journalIsUnposted($db,$tenant,$prior->journalId)) {
                    return D::Unavailable;
                }
                if (!$terminal) {
                    if ($path->operation->isSuccessful()) {
                        return D::Unavailable;
                    }
                    return $path->operation->isFailed() ? D::ExceptionRestorationFailure : D::ExceptionRestorationPending;
                }
                $exit = $events['EXCEPTION_RESOLVED_UNPAID'][0];
                $exitActorMatches = ($exit->cause === 'SYSTEM' && $exit->actor_id === null)
                    || ($exit->cause === 'STAFF' && self::id($exit->actor_id) !== null);
                return $exitActorMatches && in_array($r->resolved_by_staff,[true,1,'1','t'],true) && $path->operation->succeededBy($final)
                    && ($r->provider_finality_ref === null || $path->operation->matchesResourceFinalityRef)
                    ? D::LiveExceptionUnpaidAfterRelease : D::Unavailable;
            }
            if ($path->restoration) {
                if ($r->payout_external_ref_id !== null || $r->hold_disposition !== null || isset($events['PAYOUT_CLAIMED'])
                    || !(($this->registry)($db,$tenant,$withdrawalId,null,'ABSENT',null,null))
                    || !$this->funds->untouched($db,$tenant,$r->reference,$path->holdId,$journalId)) {
                    return D::Unavailable;
                }
                $source = $origin[0];
                $agent = $source->cause === 'AGENT_ACTION' && (string) $source->actor_id === (string) $r->agent_id;
                $player = $source->cause === 'PLAYER' && (string) $source->actor_id === (string) $playerRefId;
                $processing = $source->from_status === 'PROCESSING';
                $revoked = StoredInstant::tryParse($r->revoked_at);
                if ((!$agent && !$player) || ($processing && !$agent) || (($r->revoked_at === null) !== ($r->revoke_cause === null))
                    || ($r->revoked_at !== null && (!$revoked || $revoked < $origin[1] || $revoked > ($final ?? $asOf)))
                    || ($r->agent_id !== null && $terminal && (!$revoked || !is_string($r->revoke_cause)))
                    || !$this->reasons->matchesCancellation($db,$tenant,$withdrawalId,(int)$r->assignment_version,
                        $agent ? 'AGENT' : 'PLAYER',(int)$source->actor_id,$processing,$r->revoke_cause)) {
                    return D::Unavailable;
                }
                if ($r->status === 'CANCELLED' && $path->operation->succeededBy($final) && $path->operation->matchesResourceFinalityRef) {
                    return $processing ? D::CancelledWithAgentAttestation : D::CancelledBeforeProcessing;
                }
                return in_array($r->status,['CANCEL_PENDING','PROVIDER_RELEASE_PENDING'],true)
                    && ($r->status !== 'PROVIDER_RELEASE_PENDING' || !$path->operation->isUnattempted()) && !$path->operation->isSuccessful()
                    && !$path->operation->isFailed() ? D::RestorationPending : D::Unavailable;
            }

            $payoutId = self::id($r->payout_external_ref_id);
            $outcome = match ($r->status) {
                'CONFIRMED' => 'SUCCESSFUL', 'EXCEPTION_RESOLVED_UNPAID' => 'TERMINAL_FAILED', default => 'ACTIVE',
            };
            if (!$payoutId || !self::id($r->agent_id) || $origin[0]->from_status !== 'PROCESSING'
                || !(($this->registry)($db,$tenant,$withdrawalId,$payoutId,$outcome,$origin[1],$final))) {
                return D::Unavailable;
            }
            if ($r->status === 'CONFIRMED') {
                return $path->operation->succeededBy($final) && $this->funds->journalIsUnposted($db,$tenant,$path->holdId)
                    && $this->credits->inspectOnPrimary($db,$tenant,$withdrawalId,$journalId,$intent,$playerRefId,$amount) === WithdrawalCreditAssessment::NormalCreditMatched
                    ? D::ConfirmedCredit : D::Unavailable;
            }
            if (!$this->funds->untouched($db,$tenant,$r->reference,$path->holdId,$journalId)) {
                return D::Unavailable;
            }
            return match ($r->status) {
                'PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING' => $r->hold_disposition === null && !$path->operation->isSuccessful()
                    && !$path->operation->isFailed() && !$path->operation->isAmbiguous() ? D::PayoutClaimRecorded : D::Unavailable,
                'RECOVERY_PENDING' => $r->hold_disposition === null && $path->operation->isAmbiguous() ? D::ConfirmationRecovery : D::Unavailable,
                'EXCEPTION_REVIEW' => $path->operation->isFailed() && $attempt !== null && $attempt <= $events['EXCEPTION_REVIEW'][1] && in_array($r->hold_disposition,['LAPSED_OR_NOT_FOUND','LIVE_CONFIRM_REJECTED'],true)
                    ? D::ExceptionReview : D::Unavailable,
                'EXCEPTION_RESOLVED_UNPAID' => $path->operation->isFailed() && $attempt !== null && $attempt <= ($events['EXCEPTION_REVIEW'][1] ?? null)
                    && in_array($r->resolved_by_staff,[true,1,'1','t'],true) && $r->hold_disposition === 'LAPSED_OR_NOT_FOUND'
                    && $r->provider_finality_ref === null && ($events['EXCEPTION_RESOLVED_UNPAID'][0]->cause ?? null) === 'STAFF'
                    && self::id($events['EXCEPTION_RESOLVED_UNPAID'][0]->actor_id) ? D::LapsedExceptionUnpaidRecorded : D::Unavailable,
                default => D::Unavailable,
            };
        } catch (InvalidArgumentException|UnexpectedValueException) {
            return D::Unavailable;
        }
    }

    private static function id(mixed $value): ?int
    {
        $id = filter_var($value,FILTER_VALIDATE_INT,['options'=>['min_range'=>1]]);
        return $id !== false && (string) $id === (string) $value ? $id : null;
    }
}
