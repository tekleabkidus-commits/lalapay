<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDisposition;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDispositionReader;
use Closure;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use stdClass;

/** Player-safe status of one session after the withdrawal owner reconciles independent intent and finality. */
final readonly class WithdrawalPlayerOutcomeReader
{
    /** @param Closure(Connection,TenantId,int,int):(?string) $cancellationCategory */
    public function __construct(private TenantReadSnapshot $snapshot, private WithdrawalDispositionReader $dispositions,
        private Closure $cancellationCategory) {}

    /** @return array{status:string,destinationSuffix?:string,category?:string}|null */
    public function forSession(Connection $db, TenantId $tenant, int $sessionId, stdClass $bound,
        Money $originalAmount, int $journalId, JournalIntent $intent, DateTimeImmutable $asOf): ?array
    {
        $this->snapshot->assertActive($db,$tenant);
        if ($bound->direction !== 'WITHDRAWAL' || $bound->currency !== 'ETB' || $bound->amount !== $originalAmount->toString()
            || (string) $bound->integration_id !== (string) $intent->integration()) {
            return null;
        }
        $withdrawal = (int) $bound->id;
        $disposition = $this->dispositions->inspectOnPrimary($db,$tenant,$withdrawal,(int) $bound->player_ref_id,
            $originalAmount,$journalId,$intent,$asOf,$sessionId);
        if ($bound->status === 'CONFIRMED' && $disposition === WithdrawalDisposition::ConfirmedCredit) {
            $rows = $db->select(<<<'SQL'
                SELECT d.payment_method_id, d.destination_masked, d.snapshotted_at, w.payment_method_id AS requested_method, w.created_at
                FROM public.withdrawal_requests w LEFT JOIN public.withdrawal_payout_destination_snapshots d
                    ON d.tenant_id=w.tenant_id AND d.withdrawal_id=w.id
                WHERE w.tenant_id=? AND w.id=? AND w.checkout_session_id=? AND w.player_ref_id=? LIMIT 2
                SQL, [$tenant->value,$withdrawal,$sessionId,$bound->player_ref_id],false);
            $echo = count($rows) === 1 ? $rows[0] : null;
            if (!$echo || !is_string($echo->destination_masked) || preg_match('/\A(?:••••|\*\*\*\*) ([A-Z0-9]{4})\z/u',$echo->destination_masked,$suffix) !== 1
                || filter_var($echo->payment_method_id,FILTER_VALIDATE_INT,['options'=>['min_range'=>1]]) === false
                || (string) $echo->payment_method_id !== (string) $echo->requested_method) {
                return null;
            }
            $at = StoredInstant::tryParse($echo->snapshotted_at);
            return $at !== null && $at == StoredInstant::tryParse($echo->created_at) && $at <= $asOf
                ? ['status'=>'withdrawalPaid','destinationSuffix'=>$suffix[1]] : null;
        }
        if ($bound->status === 'CANCELLED' && in_array($disposition,[WithdrawalDisposition::CancelledWithAgentAttestation,WithdrawalDisposition::CancelledBeforeProcessing],true)) {
            $rows = $db->select('SELECT assignment_version FROM public.withdrawal_requests
                WHERE tenant_id=? AND id=? AND checkout_session_id=? AND player_ref_id=? LIMIT 2',
                [$tenant->value,$withdrawal,$sessionId,$bound->player_ref_id],false);
            $version = count($rows) === 1 ? filter_var($rows[0]->assignment_version,FILTER_VALIDATE_INT,['options'=>['min_range'=>0]]) : false;
            $category = $version === false ? null : ($this->cancellationCategory)($db,$tenant,$withdrawal,$version);
            return in_array($category,['destinationIssue','operational','generic','playerCancelled','providerCancelled'],true)
                ? ['status'=>'withdrawalCancelled','category'=>$category] : null;
        }
        return match ($disposition) {
            WithdrawalDisposition::HeldAwaitingAssignment => ['status'=>'findingAgent'],
            WithdrawalDisposition::PayoutClaimRecorded, WithdrawalDisposition::ConfirmationRecovery => ['status'=>'processing'],
            WithdrawalDisposition::RestorationPending => ['status'=>'withdrawalCancellationPending'],
            default => null,
        };
    }
}
