<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Deposits\Domain\ValueObjects\RoutedCreditAssessment as Assessment;
use App\Modules\FloatLedger\Application\Contracts\RoutedDebitEvidence as Debit;
use App\Modules\FloatLedger\Application\Contracts\RoutedDebitReader;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalFinalityReader;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Read-only reconciliation of one Flow 2/3/4 credit against its Phase-A identities and intended credit amount. */
final readonly class RoutedCreditReconciliation
{
    public function __construct(private TenantReadSnapshot $snapshot, private JournalFinalityReader $journal, private RoutedDebitReader $ledger) {}

    public function inspect(int $depositId, int $journalId, JournalIntent $intent, int $playerRefId, Money $credit): Assessment
    {
        return $this->snapshot->run(fn (Connection $db, TenantId $tenant) =>
            $this->inspectOnPrimary($db, $tenant, $depositId, $journalId, $intent, $playerRefId, $credit));
    }

    public function inspectOnPrimary(
        Connection $db, TenantId $tenant, int $depositId, int $journalId, JournalIntent $intent, int $playerRefId, Money $credit,
    ): Assessment {
        if (min($depositId, $journalId, $playerRefId) < 1 || !$credit->isPositive() || !$intent->isPlayerCredit()) {
            throw new InvalidArgumentException('Expected a routed deposit financial credit identity.');
        }
        $this->snapshot->assertActive($db, $tenant);
        if ($tenant !== $intent->tenantBinding()) {
            throw new InvalidArgumentException('Credit review requires its current tenant binding.');
        }
        $rows = $db->select(<<<'SQL'
            SELECT d.reference, d.player_ref_id, d.status, d.confirmed_amount, d.currency, d.finalized_at, d.provider_finality_ref, a.agent_id
            FROM public.deposit_requests d LEFT JOIN public.deposit_assignments a
              ON a.tenant_id = d.tenant_id AND a.deposit_id = d.id
            WHERE d.tenant_id = ? AND d.id = ? AND d.integration_id = ? LIMIT 2
            SQL, [$tenant->value, $depositId, $intent->integration()], false);
        if ($rows === []) {
            return Assessment::Unavailable;
        }
        $row = $rows[0];
        if (count($rows) !== 1 || !is_string($row->reference) || !$intent->hasTransactionReference($row->reference)
            || (string) $row->player_ref_id !== (string) $playerRefId || !is_string($row->status)
            || $row->currency !== $credit->currency()->value || ($row->provider_finality_ref !== null && !is_string($row->provider_finality_ref))
            || (int) $row->agent_id <= 0 || (string) (int) $row->agent_id !== (string) $row->agent_id) {
            return Assessment::ConflictingEvidence;
        }

        try {
            $journal = $this->journal->finality($db, $tenant, $journalId, $intent, $row->provider_finality_ref);
            if ($journal === null) {
                return Assessment::Unavailable;
            }
            if ($row->confirmed_amount === null || !Money::fromWire(['amount' => $row->confirmed_amount, 'currency' => $row->currency])->equals($credit)) {
                return Assessment::ConflictingEvidence;
            }
            $finalized = $row->finalized_at === null ? null : StoredInstant::parse($row->finalized_at);
            $debit = $this->ledger->inspect($db, $tenant, $depositId, $row->reference, (int) $row->agent_id, $journalId, $credit, $finalized);
        } catch (UnexpectedValueException|InvalidArgumentException) {
            return Assessment::ConflictingEvidence;
        }
        if ($journal->isSuccessful()) {
            return $journal->matchesResourceFinalityRef && $row->status === 'CONFIRMED' && $finalized !== null
                && $journal->succeededBy($finalized) && $debit === Debit::ConvertedDebit
                ? Assessment::MatchedPostedEffect : Assessment::ConflictingEvidence;
        }
        if ($row->provider_finality_ref !== null) {
            return Assessment::ConflictingEvidence;
        }
        if ($journal->isFailed()) {
            return $row->status === 'FAILED_PROVIDER' && $debit === Debit::ReleasedHold && $finalized !== null
                ? Assessment::FailedWithReleasedHold : Assessment::ConflictingEvidence;
        }
        if (!in_array($row->status, ['PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING'], true) || $debit !== Debit::ActiveHold || $finalized !== null) {
            return Assessment::ConflictingEvidence;
        }
        if ($row->status === 'RECOVERY_PENDING' && $journal->isUnattempted()) {
            return Assessment::ConflictingEvidence;
        }
        return $journal->isAmbiguous() ? Assessment::AmbiguousWithActiveHold : Assessment::AwaitingProvider;
    }
}
