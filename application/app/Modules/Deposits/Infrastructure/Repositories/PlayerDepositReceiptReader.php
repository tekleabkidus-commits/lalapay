<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Deposits\Domain\ValueObjects\RoutedCreditAssessment;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use Closure;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** A player receipt requires the reconciled Phase-C effect, the request's original amount and the scoped method identity. */
final readonly class PlayerDepositReceiptReader
{
    /**
     * @param Closure(Connection,TenantId,int):(?string) $methodCode
     * @param Closure(Connection,TenantId,int,int,string,Money,Money):bool $matchesCustomization
     */
    public function __construct(
        private TenantReadSnapshot $snapshot,
        private RoutedCreditReconciliation $credits,
        private Closure $methodCode,
        private Closure $matchesCustomization,
    ) {}

    /** @return array{credited:string, method:string}|null */
    public function forSession(
        Connection $db, TenantId $tenant, int $sessionId, int $depositId, int $playerId,
        Money $requested, Money $originalCredit, int $journalId, JournalIntent $intent, DateTimeImmutable $asOf,
    ): ?array {
        $this->snapshot->assertActive($db, $tenant);
        $rows = $db->select(<<<'SQL'
            SELECT d.reference, d.payment_method_id, d.requested_amount, d.confirmed_amount, d.currency, d.finalized_at,
                   d.created_at, d.updated_at, d.customization_type, d.provider_reversal_status, a.agent_id,
                   s.payment_method_id AS shown_method, s.amount_displayed, s.snapshotted_at
            FROM public.deposit_requests d LEFT JOIN public.deposit_assignments a
              ON a.tenant_id = d.tenant_id AND a.deposit_id = d.id
            LEFT JOIN public.deposit_payment_account_snapshots s ON s.tenant_id=d.tenant_id AND s.deposit_id=d.id
            WHERE d.tenant_id=? AND d.id=? AND d.checkout_session_id=? AND d.player_ref_id=? AND d.integration_id=? AND d.status='CONFIRMED'
            LIMIT 2
            SQL, [$tenant->value, $depositId, $sessionId, $playerId, $intent->integration()], false);
        $row = count($rows) === 1 ? $rows[0] : null;
        if (!$row || $row->provider_reversal_status !== 'NONE' || !is_string($row->reference) || !$intent->hasTransactionReference($row->reference)) {
            return null;
        }
        $final = StoredInstant::tryParse($row->finalized_at);
        $created = StoredInstant::tryParse($row->created_at);
        $updated = StoredInstant::tryParse($row->updated_at);
        $methodId = filter_var($row->payment_method_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
        $agentId = filter_var($row->agent_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
        $shown = StoredInstant::tryParse($row->snapshotted_at);
        if ($methodId === false || $agentId === false || (string) $row->shown_method !== (string) $methodId
            || $row->amount_displayed !== $row->requested_amount || !$created || !$shown || !$final || !$updated
            || $shown < $created || $final < $shown || $updated < $final || $updated > $asOf) {
            return null;
        }
        try {
            $original = Money::fromWire(['amount' => $row->requested_amount, 'currency' => $row->currency]);
            $credited = Money::fromWire(['amount' => $row->confirmed_amount, 'currency' => $row->currency]);
            if (!$requested->equals($original) || !$credited->isPositive() || !$credited->equals($originalCredit)) {
                return null;
            }
            $comparison = $credited->compareTo($original);
            $kind = match (true) { $comparison < 0 => 'DOWNWARD', $comparison > 0 => 'UPWARD', default => 'NONE' };
            if ($row->customization_type !== $kind) {
                return null;
            }
            // Database/04 §4.4 stores a metadata row for every confirmed deposit, including the exact-amount case.
            if (!(($this->matchesCustomization)($db, $tenant, $depositId, $agentId, $kind, $original, $credited))) {
                return null;
            }
            if ($this->credits->inspectOnPrimary($db, $tenant, $depositId, $journalId, $intent, $playerId, $credited)
                !== RoutedCreditAssessment::MatchedPostedEffect) {
                return null;
            }
            $method = ($this->methodCode)($db, $tenant, $methodId);
            return is_string($method) && preg_match('/\A[A-Z][A-Z0-9_-]{0,63}\z/', $method) === 1
                ? ['credited' => $credited->toString(), 'method' => $method] : null;
        } catch (InvalidArgumentException|UnexpectedValueException) {
            return null;
        }
    }
}
