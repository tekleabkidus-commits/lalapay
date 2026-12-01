<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalEvidence;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalReader;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalStatus as Status;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\ReversibleOriginal;
use DomainException;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use stdClass;

/** A bounded read of direct and deferred compensation paths (database/03 §§4,6,12). */
final readonly class StoredOriginalReversalReader implements OriginalReversalReader
{
    public function __construct(private TenantContext $context) {}

    public function read(Connection $primary, TenantId $tenant, int $accountId, int $originalId): OriginalReversalEvidence
    {
        $this->context->assertBinding($tenant);
        if ($accountId < 1 || $originalId < 1) {
            throw new InvalidArgumentException('Expected positive account and original entry identifiers.');
        }

        $rows = $primary->select(<<<'SQL'
            SELECT a.currency AS account_currency, o.id AS original_id, o.entry_type AS original_type,
                   o.amount AS original_amount, o.currency AS original_currency, o.sequence AS original_sequence,
                   o.reversal_of AS original_parent, o.transfer_id AS original_transfer,
                   r.id AS reversal_id, r.float_account_id AS reversal_account, r.entry_type AS reversal_type,
                   r.amount AS reversal_amount, r.currency AS reversal_currency, r.sequence AS reversal_sequence,
                   r.transfer_id AS reversal_transfer, p.id AS obligation, p.float_account_id AS obligation_account,
                   p.status, p.amount AS obligation_amount, p.posted_reversal_entry_id AS posted_entry,
                   p.posted_at, p.written_off_case_id AS writeoff_case, p.written_off_at,
                   CASE WHEN EXISTS (SELECT 1 FROM public.pending_reversals q
                       WHERE q.tenant_id = s.tenant AND q.posted_reversal_entry_id = r.id
                       AND (p.id IS NULL OR q.id <> p.id)) THEN 1 ELSE 0 END AS other_claim
            FROM (SELECT CAST(? AS BIGINT) AS tenant, CAST(? AS BIGINT) AS account, CAST(? AS BIGINT) AS original) s
            LEFT JOIN public.agent_float_accounts a ON a.tenant_id = s.tenant AND a.id = s.account
            LEFT JOIN public.agent_float_ledger_entries o
              ON o.tenant_id = s.tenant AND o.float_account_id = s.account AND o.id = s.original
            LEFT JOIN public.agent_float_ledger_entries r
              ON r.tenant_id = s.tenant AND r.reversal_of = s.original
             AND (o.id IS NOT NULL OR r.float_account_id = s.account)
            LEFT JOIN public.pending_reversals p
              ON p.tenant_id = s.tenant AND p.original_ledger_entry_id = s.original
             AND (o.id IS NOT NULL OR p.float_account_id = s.account)
            LIMIT 2
            SQL, [$tenant->value, $accountId, $originalId], false);
        $this->context->assertBinding($tenant);

        if (count($rows) !== 1) {
            return new OriginalReversalEvidence(Status::Inconsistent);
        }
        try {
            return $this->classify($rows[0], new FloatAccountKey($tenant, $accountId));
        } catch (InvalidArgumentException|DomainException) {
            return new OriginalReversalEvidence(Status::Inconsistent);
        }
    }

    private function classify(stdClass $row, FloatAccountKey $account): OriginalReversalEvidence
    {
        $invalid = new OriginalReversalEvidence(Status::Inconsistent);
        if ($row->original_id === null) {
            return $row->reversal_id === null && $row->obligation === null
                ? new OriginalReversalEvidence(Status::MissingOriginal) : $invalid;
        }
        $sequence = StoredLedgerInteger::positive($row->original_sequence);
        $type = is_string($row->original_type) ? LedgerEntryType::tryFrom($row->original_type) : null;
        if ($type === null || $row->original_currency !== $row->account_currency
            || ($row->original_parent !== null) !== ($type === LedgerEntryType::Reversal)) {
            return $invalid;
        }
        $amount = Money::fromWire(['amount' => $row->original_amount, 'currency' => $row->original_currency]);
        $type->assertValidAmount($amount);
        $transfer = $type === LedgerEntryType::TransferIn || $type === LedgerEntryType::TransferOut;
        if ($transfer !== ($row->original_transfer !== null)) {
            return $invalid;
        }
        if ($type === LedgerEntryType::Reversal || $transfer) {
            return $row->reversal_id === null && $row->obligation === null
                ? new OriginalReversalEvidence(Status::IneligibleOriginal) : $invalid;
        }

        if ($row->reversal_id !== null) {
            StoredLedgerInteger::positive($row->reversal_id);
            $reversed = Money::fromWire(['amount' => $row->reversal_amount, 'currency' => $row->reversal_currency]);
            if ($row->reversal_type !== 'REVERSAL' || $row->reversal_transfer !== null
                || (string) $row->reversal_account !== (string) $account->accountId || (int) $row->other_claim !== 0
                || StoredLedgerInteger::positive($row->reversal_sequence) <= $sequence || !$amount->negate()->equals($reversed)) {
                return $invalid;
            }
        }
        if ($row->obligation === null) {
            if ($row->reversal_id !== null) {
                return new OriginalReversalEvidence(Status::Direct);
            }
            return new OriginalReversalEvidence(Status::NoReversal, reversibleOriginal: new ReversibleOriginal(
                $account, StoredLedgerInteger::positive($row->original_id), $type, $amount,
            ));
        }

        $debt = Money::fromWire(['amount' => $row->obligation_amount, 'currency' => $row->account_currency]);
        if ((string) $row->obligation_account !== (string) $account->accountId || !$debt->isPositive() || !$debt->equals($amount)) {
            return $invalid;
        }
        $posted = $row->status === 'POSTED';
        $writtenOff = $row->status === 'WRITTEN_OFF';
        if (($row->reversal_id !== null) !== $posted || ($row->posted_entry !== null) !== $posted
            || ($row->posted_at !== null) !== $posted || (string) $row->posted_entry !== (string) $row->reversal_id
            || ($row->writeoff_case !== null) !== $writtenOff || ($row->written_off_at !== null) !== $writtenOff) {
            return $invalid;
        }
        $status = match ($row->status) {
            'OUTSTANDING' => Status::Outstanding,
            'POSTED' => Status::Posted,
            'WRITTEN_OFF' => Status::WrittenOff,
            default => Status::Inconsistent,
        };

        return new OriginalReversalEvidence($status, StoredLedgerInteger::positive($row->obligation), $debt,
            $row->writeoff_case === null ? null : StoredLedgerInteger::positive($row->writeoff_case));
    }
}
