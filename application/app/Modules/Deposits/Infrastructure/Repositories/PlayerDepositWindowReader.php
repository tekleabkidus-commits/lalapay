<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Events\TimelineObservation;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use Closure;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use stdClass;

/** A player's submission and closed payment windows, backed by the bound request, append-only satellites and events. */
final readonly class PlayerDepositWindowReader
{
    /**
     * @param Closure(Connection,TenantId,int,?int,string):bool $registered
     * @param Closure(Connection,TenantId,int,int,string,string,string):bool $windowFunds
     */
    public function __construct(
        private TenantReadSnapshot $snapshot,
        private RoutedDepositTimelineReader $timeline,
        private Closure $registered,
        private Closure $windowFunds,
    ) {}

    /** @return array{status:string,publicReference?:string,submittedAt?:string}|null */
    public function forSession(Connection $db,TenantId $tenant,int $sessionId,stdClass $bound,DateTimeImmutable $cutoff): ?array
    {
        $this->snapshot->assertActive($db,$tenant);
        $id = filter_var($bound->id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]);
        if ($id === false || !in_array($bound->status,['EXPIRED','PAYMENT_SUBMITTED','PAYMENT_NOT_FOUND'],true)) {
            return null;
        }
        $rows = $db->select(<<<'SQL'
            SELECT d.reference,d.requested_amount,d.currency,d.created_at,d.updated_at,d.finalized_at,d.expiry_at,d.confirmed_amount,d.provider_finality_ref,
                a.agent_id,a.assigned_at,s.amount_displayed,s.snapshotted_at,s.payment_method_id AS shown_method,
                d.payment_method_id,p.deposit_id AS submission,p.submitted_at,p.external_ref_id
            FROM public.deposit_requests d
            LEFT JOIN public.deposit_assignments a ON a.tenant_id=d.tenant_id AND a.deposit_id=d.id
            LEFT JOIN public.deposit_payment_account_snapshots s ON s.tenant_id=d.tenant_id AND s.deposit_id=d.id
            LEFT JOIN public.deposit_payment_submissions p ON p.tenant_id=d.tenant_id AND p.deposit_id=d.id
            WHERE d.tenant_id=? AND d.checkout_session_id=? AND d.id=? AND d.player_ref_id=? AND d.integration_id=? AND d.status=? LIMIT 2
            SQL,[$tenant->value,$sessionId,$id,$bound->player_ref_id,$bound->integration_id,$bound->status],false);
        $r = count($rows) === 1 ? $rows[0] : null;
        if (!$r || !is_string($r->reference) || preg_match('/\ADP-[0-7][0-9A-HJKMNP-TV-Z]{25}\z/', $r->reference) !== 1
            || $r->requested_amount !== $bound->amount || $r->currency !== 'ETB' || $r->confirmed_amount !== null || $r->provider_finality_ref !== null || $r->amount_displayed !== $bound->amount
            || (string) $r->shown_method !== (string) $r->payment_method_id || filter_var($r->shown_method,FILTER_VALIDATE_INT,['options'=>['min_range'=>1]]) === false
            || filter_var($r->agent_id,FILTER_VALIDATE_INT,['options'=>['min_range'=>1]]) === false) {
            return null;
        }
        $created = StoredInstant::tryParse($r->created_at);
        $assigned = StoredInstant::tryParse($r->assigned_at);
        $shown = StoredInstant::tryParse($r->snapshotted_at);
        $expires = StoredInstant::tryParse($r->expiry_at);
        $updated = StoredInstant::tryParse($r->updated_at);
        $submitted = StoredInstant::tryParse($r->submitted_at);
        $final = StoredInstant::tryParse($r->finalized_at);
        if (!$created || !$assigned || !$shown || !$expires || !$updated || $assigned < $created || $shown < $assigned
            || $shown >= $expires || $updated < $shown || $updated > $cutoff || ($r->finalized_at !== null && (!$final || $final > $updated))) {
            return null;
        }
        if ($bound->status === 'EXPIRED') {
            if ($r->submission !== null || $final === null || $final < $expires
                || !(($this->registered)($db,$tenant,$id,null,$bound->status))) {
                return null;
            }
        } else {
            $ref = filter_var($r->external_ref_id,FILTER_VALIDATE_INT,['options'=>['min_range'=>1]]);
            if (!$submitted || $submitted < $shown || $submitted >= $expires || $submitted > $updated || $ref === false
                || ($bound->status === 'PAYMENT_SUBMITTED' ? $final !== null : !$final || $final < $submitted)
                || !(($this->registered)($db,$tenant,$id,$ref,$bound->status))) {
                return null;
            }
        }
        if (!(($this->windowFunds)($db,$tenant,$id,(int) $r->agent_id,$r->reference,$r->amount_displayed,$bound->status))) {
            return null;
        }

        $previous = null;
        $witness = static function (stdClass $event,DateTimeImmutable $at) use (&$previous,$created,$assigned,$shown,$submitted,$final,$updated,$bound,$r): bool {
            if ($at < $created || $at > $updated || ($previous !== null && $at < $previous)) {
                return false;
            }
            $previous = $at;
            return match ($event->to_status) {
                'CREATED' => $at == $created && $event->cause === 'PLAYER' && (string) $event->actor_id === (string) $bound->player_ref_id,
                'AGENT_ASSIGNED' => $at == $assigned && $event->cause === 'SYSTEM' && $event->actor_id === null,
                'AWAITING_PAYMENT' => $at == $shown && $event->cause === 'SYSTEM' && $event->actor_id === null,
                'PAYMENT_SUBMITTED' => $at == $submitted && $event->cause === 'PLAYER' && (string) $event->actor_id === (string) $bound->player_ref_id,
                'EXPIRED' => $at == $final && $event->cause === 'SYSTEM' && $event->actor_id === null,
                'PAYMENT_NOT_FOUND' => $at == $final && $event->cause === 'AGENT_ACTION' && (string) $event->actor_id === (string) $r->agent_id,
                default => false,
            };
        };
        if ($this->timeline->inspectOnPrimary($db,$tenant,$id,20,$witness) !== TimelineObservation::Consistent) {
            return null;
        }
        return match ($bound->status) {
            'EXPIRED' => ['status'=>'paymentWindowExpired','publicReference'=>$r->reference],
            'PAYMENT_NOT_FOUND' => ['status'=>'paymentNotFound','publicReference'=>$r->reference],
            default => ['status'=>'submitted','submittedAt'=>$submitted->setTimezone(new DateTimeZone('UTC'))->format('Y-m-d\TH:i:s.u\Z')],
        };
    }
}
