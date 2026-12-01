<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\CurrencyMismatch;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupLedgerObservation;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupLedgerReceipt;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;
use DomainException;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use OverflowException;
use stdClass;

/** Flow 17 ledger-side readback. Missing or contradictory facts cannot establish rollback or a retry. */
final readonly class StaffTopupLedgerReader
{
    public function __construct(private Connection $primary, private TenantContext $tenantContext) {}

    public function inspect(StaffOperationReference $reference): ?StaffTopupLedgerReceipt
    {
        return $this->observe($reference)->receipt;
    }

    public function observe(StaffOperationReference $reference): StaffTopupLedgerObservation
    {
        $this->tenantContext->assertBinding($reference->tenant);

        return (new TenantReadSnapshot($this->primary, $this->tenantContext))->run(
            fn (Connection $db): StaffTopupLedgerObservation => $this->observeOnPrimary($db, $reference),
        );
    }

    public function observeOnPrimary(Connection $db, StaffOperationReference $reference): StaffTopupLedgerObservation
    {
        $tenant = $reference->tenant;
        (new TenantReadSnapshot($this->primary, $this->tenantContext))->assertActive($db, $tenant);
        // operation_reference is TEXT. Older UUIDs can contain uppercase hex.
        $rows = $db->select(<<<'SQL'
            SELECT e.id, e.float_account_id, e.sequence, e.entry_type, e.amount, e.currency, e.balance_after,
                   e.actor_type, e.actor_id, e.reason, e.correlation_id, e.created_at, e.transaction_reference,
                   e.transfer_id, e.provider_operation_id, e.reversal_of, a.agent_id, a.currency AS account_currency,
                   a.last_sequence, a.ledger_balance, p.sequence AS prior_sequence, p.amount AS prior_amount,
                   p.entry_type AS prior_type, p.currency AS prior_currency, p.balance_after AS prior_balance,
                   (SELECT COUNT(*) FROM public.agent_float_ledger_entries s
                     WHERE s.tenant_id = e.tenant_id AND s.float_account_id = e.float_account_id
                       AND s.sequence = e.sequence) AS sequence_claims
            FROM public.agent_float_ledger_entries e
            LEFT JOIN public.agent_float_accounts a ON a.tenant_id = e.tenant_id AND a.id = e.float_account_id
            LEFT JOIN public.agent_float_ledger_entries p ON p.tenant_id = e.tenant_id
              AND p.float_account_id = e.float_account_id AND p.sequence = e.sequence - 1
            WHERE e.tenant_id = ? AND lower(e.operation_reference) = ?
            LIMIT 2
            SQL, [$tenant->value, $reference->uuid], false);
        $this->tenantContext->assertBinding($tenant);
        if ($rows === []) {
            return StaffTopupLedgerObservation::noVisibleClaim($reference);
        }
        if (count($rows) !== 1) {
            return StaffTopupLedgerObservation::unverifiedClaim($reference);
        }
        try {
            $receipt = $this->receipt($rows[0], $reference);
        } catch (DomainException|InvalidArgumentException|OverflowException|CurrencyMismatch) {
            $receipt = null;
        }

        return $receipt === null ? StaffTopupLedgerObservation::unverifiedClaim($reference) : StaffTopupLedgerObservation::withReceipt($receipt);
    }

    private function receipt(stdClass $row, StaffOperationReference $reference): ?StaffTopupLedgerReceipt
    {
        $time = StoredInstant::tryParse($row->created_at);
        if ($time === null || $row->entry_type !== LedgerEntryType::AdminTopup->value || $row->actor_type !== 'TENANT_USER'
            || !is_string($row->reason) || trim($row->reason) === '' || !is_string($row->correlation_id) || trim($row->correlation_id) === ''
            || $row->account_currency !== $row->currency || $row->transaction_reference !== null || $row->provider_operation_id !== null
            || $row->transfer_id !== null || $row->reversal_of !== null || !in_array($row->sequence_claims, [1, '1'], true)) {
            return null;
        }

        $account = new FloatAccountKey($reference->tenant, StoredLedgerInteger::positive($row->float_account_id));
        $sequence = StoredLedgerInteger::positive($row->sequence);
        $head = StoredLedgerInteger::positive($row->last_sequence);
        $entry = new LedgerMovement($account, $sequence, LedgerEntryType::AdminTopup,
            Money::fromWire(['currency' => $row->currency, 'amount' => $row->amount]),
            Money::fromWire(['currency' => $row->currency, 'amount' => $row->balance_after]));
        if ($head < $sequence || ($head === $sequence
            && !$entry->balanceAfter->equals(Money::fromWire(['currency' => $row->currency, 'amount' => $row->ledger_balance])))) {
            return null;
        }

        $previous = null;
        if ($row->prior_sequence !== null) {
            $type = is_string($row->prior_type) ? LedgerEntryType::tryFrom($row->prior_type) : null;
            if ($type === null || $row->prior_currency !== $row->currency) {
                return null;
            }
            $previous = new LedgerMovement($account, StoredLedgerInteger::positive($row->prior_sequence), $type,
                Money::fromWire(['currency' => $row->prior_currency, 'amount' => $row->prior_amount]),
                Money::fromWire(['currency' => $row->prior_currency, 'amount' => $row->prior_balance]));
            if ($previous->sequence === 1) {
                $previous->assertFollows(null);
            }
        }
        $entry->assertFollows($previous);

        return new StaffTopupLedgerReceipt($reference, StoredLedgerInteger::positive($row->id), StoredLedgerInteger::positive($row->agent_id),
            StoredLedgerInteger::positive($row->actor_id), $row->reason, $row->correlation_id, $time, $entry, $previous);
    }
}
