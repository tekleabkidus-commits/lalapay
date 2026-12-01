<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\WithdrawalCreditEvidence as Evidence;
use App\Modules\FloatLedger\Application\Contracts\WithdrawalCreditReader;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalFinalityReader;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalCreditAssessment as Assessment;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalPriorConfirmation;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Confirms the posted credit shape of one known successful withdrawal journal without settling a request. */
final readonly class WithdrawalCreditReconciliation
{
    public function __construct(private TenantReadSnapshot $snapshot, private JournalFinalityReader $journal, private WithdrawalCreditReader $ledger) {}

    public function inspect(int $withdrawalId, int $journalId, JournalIntent $intent, int $playerRefId, Money $amount, ?WithdrawalPriorConfirmation $prior = null): Assessment
    {
        return $this->snapshot->run(fn (Connection $db, TenantId $tenant) =>
            $this->inspectOnPrimary($db, $tenant, $withdrawalId, $journalId, $intent, $playerRefId, $amount, $prior));
    }

    public function inspectOnPrimary(Connection $db, TenantId $tenant, int $withdrawalId, int $journalId, JournalIntent $intent,
        int $playerRefId, Money $amount, ?WithdrawalPriorConfirmation $prior = null): Assessment
    {
        $this->snapshot->assertActive($db, $tenant);
        if (min($withdrawalId, $journalId, $playerRefId) < 1 || !$amount->isPositive() || !$intent->isWithdrawalConfirmation()) {
            throw new InvalidArgumentException('Expected a withdrawal confirmation identity.');
        }

        if ($tenant !== $intent->tenantBinding()) {
            throw new InvalidArgumentException('Withdrawal review requires its current tenant binding.');
        }
        $rows = $db->select(<<<'SQL'
            SELECT w.reference, w.player_ref_id, w.amount, w.currency, w.status, w.finalized_at, w.provider_finality_ref,
                   w.hold_disposition, w.payout_external_ref_id, w.assignment_version,
                   a.agent_id, a.assignment_version AS active_assignment_version
            FROM public.withdrawal_requests w LEFT JOIN public.withdrawal_assignments a
              ON a.tenant_id = w.tenant_id AND a.withdrawal_id = w.id AND a.revoked_at IS NULL
            WHERE w.tenant_id = ? AND w.id = ? AND w.integration_id = ? LIMIT 2
            SQL, [$tenant->value, $withdrawalId, $intent->integration()], false);
        if ($rows === []) {
            return Assessment::Unavailable;
        }
        $row = $rows[0];
        if (count($rows) !== 1 || !is_string($row->reference) || !$intent->hasTransactionReference($row->reference)
            || !self::positiveId($row->player_ref_id) || (int) $row->player_ref_id !== $playerRefId
            || !self::positiveId($row->agent_id) || !self::positiveId($row->payout_external_ref_id)
            || !self::positiveId($row->assignment_version) || !self::positiveId($row->active_assignment_version)
            || (int) $row->assignment_version !== (int) $row->active_assignment_version
            || !is_string($row->provider_finality_ref) || trim($row->provider_finality_ref) === ''
            || !in_array($row->status, ['CONFIRMED', 'EXCEPTION_RESOLVED_CREDIT_AGENT'], true)
            || !in_array($row->hold_disposition, [null, 'LAPSED_OR_NOT_FOUND', 'LIVE_CONFIRM_REJECTED'], true)) {
            return Assessment::ConflictingEvidence;
        }

        if ($prior !== null && ($row->status !== 'EXCEPTION_RESOLVED_CREDIT_AGENT' || $prior->journalId === $journalId
            || $prior->intent->tenantBinding() !== $tenant || $prior->intent->integration() !== $intent->integration()
            || !$prior->intent->hasTransactionReference($row->reference) || $prior->intent->sharesIdempotencyKey($intent))) {
            return Assessment::ConflictingEvidence;
        }

        try {
            $finalizedAt = StoredInstant::parse($row->finalized_at);
            if (!Money::fromWire(['amount' => $row->amount, 'currency' => $row->currency])->equals($amount)) {
                return Assessment::ConflictingEvidence;
            }
            $journal = $this->journal->finality($db, $tenant, $journalId, $intent, $row->provider_finality_ref);
            if ($journal === null) {
                return Assessment::Unavailable;
            }
            if (!$journal->isSuccessful() || !$journal->matchesResourceFinalityRef) {
                return Assessment::ConflictingEvidence;
            }
            $effect = $this->ledger->inspect($db, $tenant, $row->reference, (int) $row->agent_id, $journalId, $amount, $finalizedAt, $prior?->journalId);
            if ($prior !== null) {
                if ($effect !== Evidence::ExceptionWithMatchedPriorJournal || $row->hold_disposition === null) {
                    return Assessment::ConflictingEvidence;
                }
                $failure = $this->journal->finality($db, $tenant, $prior->journalId, $prior->intent, null);
                if ($failure === null) {
                    return Assessment::PriorFailureUnverified;
                }
                $lastAttemptAt = $failure->lastAttemptAt();

                return $failure->isFailed() && $lastAttemptAt !== null && $lastAttemptAt <= $finalizedAt
                    ? Assessment::LateSuccessWithLinkedFailedConfirmation : Assessment::ConflictingEvidence;
            }
        } catch (UnexpectedValueException|InvalidArgumentException) {
            return Assessment::ConflictingEvidence;
        }

        if ($row->status === 'CONFIRMED') {
            return $effect === Evidence::Normal && $row->hold_disposition !== 'LAPSED_OR_NOT_FOUND'
                ? Assessment::NormalCreditMatched : Assessment::ConflictingEvidence;
        }
        if ($effect === Evidence::ExceptionWithoutPriorJournal && $row->hold_disposition === 'LAPSED_OR_NOT_FOUND') {
            return Assessment::LateSuccessWithLapsedExceptionCredit;
        }

        return $effect === Evidence::ExceptionWithPriorJournal && $row->hold_disposition !== null
            ? Assessment::PriorFailureUnverified : Assessment::ConflictingEvidence;
    }

    private static function positiveId(mixed $value): bool
    {
        return (is_int($value) || (is_string($value) && (string) (int) $value === $value)) && (int) $value > 0;
    }
}
