<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalReader;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalStatus;
use App\Modules\FloatLedger\Domain\ValueObjects\RecoveryReceiptStatus as Status;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use JsonException;
use stdClass;

/** Read the permanent staff evaluation receipt and its recorded FIFO prefix (database/02 §5.17). */
final readonly class RecoveryReceiptInspection
{
    public function __construct(private TenantReadSnapshot $snapshot, private OriginalReversalReader $ledger) {}

    public function inspect(int $accountId, string $operationReference, int $maximumItems): Status
    {
        if ($accountId < 1 || trim($operationReference) === '' || $maximumItems < 1) {
            throw new InvalidArgumentException('Expected an account, an operation reference and a positive item budget.');
        }
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($accountId, $operationReference, $maximumItems): Status {
            // Check the JSON shape in storage and avoid materializing a receipt exceeding the caller's item budget.
            $bindings = [$tenant->value, $accountId, $operationReference];
            $sizes = $db->getDriverName() === 'pgsql' ? $db->select(<<<'SQL'
                SELECT CASE WHEN jsonb_typeof(posted_items) = 'array' THEN jsonb_array_length(posted_items) END AS n
                FROM public.obligation_evaluation_runs WHERE tenant_id = ? AND float_account_id = ? AND operation_reference = ? LIMIT 2
                SQL, $bindings, false) : $db->select(<<<'SQL'
                SELECT CASE WHEN json_valid(posted_items) THEN CASE WHEN json_type(posted_items) = 'array'
                     THEN json_array_length(posted_items) END END AS n
                FROM public.obligation_evaluation_runs WHERE tenant_id = ? AND float_account_id = ? AND operation_reference = ? LIMIT 2
                SQL, $bindings, false);
            if ($sizes === []) {
                return Status::Missing;
            }
            if (count($sizes) !== 1 || $sizes[0]->n === null) {
                return Status::Inconsistent;
            }
            $sameKey = $db->select(<<<'SQL'
                SELECT 1 FROM public.obligation_evaluation_runs
                WHERE tenant_id = ? AND operation_reference = ? LIMIT 2
                SQL, [$tenant->value, $operationReference], false);
            if (count($sameKey) !== 1) {
                return Status::Inconsistent;
            }
            if ((int) $sizes[0]->n > $maximumItems) {
                return Status::Incomplete;
            }
            $rows = $db->select(<<<'SQL'
                SELECT a.currency, r.outcome, r.available_before, r.available_after, r.stopped_at_obligation_id,
                       r.executed_at, r.operation_reference, r.posted_items AS items
                FROM public.obligation_evaluation_runs r
                LEFT JOIN public.agent_float_accounts a ON a.tenant_id = r.tenant_id AND a.id = r.float_account_id
                WHERE r.tenant_id = ? AND r.float_account_id = ? AND r.operation_reference = ?
                LIMIT 2
                SQL, $bindings, false);
            if ($rows === []) {
                return Status::Missing;
            }
            $run = $rows[0];
            if (count($rows) !== 1 || $run->currency === null) {
                return Status::Inconsistent;
            }
            try {
                return $this->compareItems($db, $tenant, $accountId, $run, $maximumItems);
            } catch (InvalidArgumentException|JsonException) {
                return Status::Inconsistent;
            }
        });
    }

    private function compareItems(Connection $db, TenantId $tenant, int $accountId, stdClass $run, int $maximumItems): Status
    {
        $items = json_decode($run->items, false, flags: JSON_THROW_ON_ERROR);
        if (!is_array($items) || $run->outcome !== ($items === [] ? 'NO_OP' : 'POSTED')) {
            return Status::Inconsistent;
        }
        $available = Money::fromWire(['amount' => $run->available_before, 'currency' => $run->currency]);
        $after = Money::fromWire(['amount' => $run->available_after, 'currency' => $run->currency]);
        if ($available->toMinor() < 0 || $after->toMinor() < 0) {
            return Status::Inconsistent;
        }

        $executed = $this->createdAt($run->executed_at);
        $seen = [];
        $postedEntries = [];
        $previousTime = null;
        $previousId = 0;
        $previousSequence = null;
        foreach ($items as $item) {
            if (!$item instanceof stdClass || !is_int($item->pending_reversal_id ?? null)
                || !is_int($item->ledger_entry_id ?? null) || min($item->pending_reversal_id, $item->ledger_entry_id) < 1) {
                return Status::Inconsistent;
            }
            $id = $item->pending_reversal_id;
            $row = $this->obligation($db, $tenant, $accountId, $id);
            if ($row === null || $row->status !== 'POSTED' || (string) $row->posted_reversal_entry_id !== (string) $item->ledger_entry_id
                || $row->sequence === null || ($previousSequence !== null && StoredLedgerInteger::positive($row->sequence) - 1 !== $previousSequence)) {
                return Status::Inconsistent;
            }
            $evidence = $this->ledger->read($db, $tenant, $accountId, StoredLedgerInteger::positive($row->original_ledger_entry_id));
            $amount = Money::fromWire(['amount' => $item->amount ?? null, 'currency' => $run->currency]);
            $time = $this->createdAt($row->created_at);
            if ($evidence->status !== OriginalReversalStatus::Posted || $evidence->obligationId !== $id
                || !$evidence->obligationAmount?->equals($amount) || $amount->compareTo($available) > 0
                || ($previousTime !== null && [$time, $id] <= [$previousTime, $previousId])) {
                return Status::Inconsistent;
            }
            $available = $available->subtract($amount);
            $previousTime = $time;
            $previousId = $id;
            $previousSequence = StoredLedgerInteger::positive($row->sequence);
            $seen[$id] = true;
            $postedEntries[$item->ledger_entry_id] = true;
        }

        if (!$after->equals($available)) {
            return Status::Inconsistent;
        }
        if ($seen !== []) {
            $claims = $this->otherClaims($db, $tenant, $accountId, $run->operation_reference, $seen, $postedEntries, $maximumItems);
            if ($claims !== Status::RecordedItemsConsistent) {
                return $claims;
            }
        }

        $stopKey = null;
        if ($run->stopped_at_obligation_id !== null) {
            $id = StoredLedgerInteger::positive($run->stopped_at_obligation_id);
            $row = $this->obligation($db, $tenant, $accountId, $id);
            if ($row === null) {
                return Status::Inconsistent;
            }
            // Its status can change after the evaluation, but its identity and full amount are immutable.
            $evidence = $this->ledger->read($db, $tenant, $accountId, StoredLedgerInteger::positive($row->original_ledger_entry_id));
            if (!in_array($evidence->status, [OriginalReversalStatus::Outstanding, OriginalReversalStatus::Posted,
                OriginalReversalStatus::WrittenOff], true) || $evidence->obligationId !== $id || $evidence->obligationAmount === null
                || $evidence->obligationAmount->compareTo($available) <= 0
                || ($previousTime !== null && [$this->createdAt($row->created_at), $id] <= [$previousTime, $previousId])) {
                return Status::Inconsistent;
            }
            $stopKey = [$this->createdAt($row->created_at), $id];
            $seen[$id] = true;
        }

        // Older open debt omitted by the receipt precludes proof of an unskipped FIFO prefix.
        // The observed timestamps alone do not prove commit order across two transactions.
        // A bounded scan also covers obligations subsequently settled through another path.
        $limit = $maximumItems > PHP_INT_MAX - count($seen) - 1 ? PHP_INT_MAX : $maximumItems + count($seen) + 1;
        $candidates = $db->select(<<<'SQL'
            SELECT id, created_at, status, posted_at, written_off_at FROM public.pending_reversals
            WHERE tenant_id = ? AND float_account_id = ? ORDER BY id LIMIT ?
            SQL, [$tenant->value, $accountId, $limit], false);
        if (count($candidates) >= $limit) {
            return Status::Incomplete;
        }
        foreach ($candidates as $candidate) {
            $id = StoredLedgerInteger::positive($candidate->id);
            if (isset($seen[$id])) {
                continue;
            }
            $created = $this->createdAt($candidate->created_at);
            if ($created > $executed || ($stopKey !== null && [$created, $id] > $stopKey)) {
                continue;
            }
            $settled = match ($candidate->status) {
                'OUTSTANDING' => null,
                'POSTED' => $this->createdAt($candidate->posted_at),
                'WRITTEN_OFF' => $this->createdAt($candidate->written_off_at),
                default => throw new InvalidArgumentException('Unknown obligation status.'),
            };
            if ($settled === null || $settled >= $executed) {
                return Status::Incomplete;
            }
        }

        return Status::RecordedItemsConsistent;
    }

    /**
     * One original recovery can appear in only one permanent staff receipt. Bound both the
     * number of other receipts and the total item payload read within the same account snapshot.
     * @param array<int, true> $obligations
     * @param array<int, true> $entries
     */
    private function otherClaims(Connection $db, TenantId $tenant, int $accountId, string $reference,
        array $obligations, array $entries, int $budget): Status
    {
        $lookahead = $budget === PHP_INT_MAX ? $budget : $budget + 1;
        $bindings = [$tenant->value, $accountId, $reference, $lookahead];
        $others = $db->getDriverName() === 'pgsql' ? $db->select(<<<'SQL'
            SELECT operation_reference, CASE WHEN jsonb_typeof(posted_items) = 'array' THEN jsonb_array_length(posted_items) END AS n
            FROM public.obligation_evaluation_runs WHERE tenant_id = ? AND float_account_id = ? AND operation_reference <> ?
            ORDER BY operation_reference LIMIT ?
            SQL, $bindings, false) : $db->select(<<<'SQL'
            SELECT operation_reference, CASE WHEN json_valid(posted_items) THEN CASE WHEN json_type(posted_items) = 'array'
                 THEN json_array_length(posted_items) END END AS n
            FROM public.obligation_evaluation_runs WHERE tenant_id = ? AND float_account_id = ? AND operation_reference <> ?
            ORDER BY operation_reference LIMIT ?
            SQL, $bindings, false);
        if (count($others) > $budget) {
            return Status::Incomplete;
        }
        foreach ($others as $other) {
            if ($other->n === null || (int) $other->n > $budget) {
                return Status::Incomplete;
            }
            $count = (int) $other->n;
            if ($count === 0) {
                continue;
            }
            $budget -= $count;
            $rows = $db->select(<<<'SQL'
                SELECT posted_items FROM public.obligation_evaluation_runs
                WHERE tenant_id = ? AND float_account_id = ? AND operation_reference = ? LIMIT 2
                SQL, [$tenant->value, $accountId, $other->operation_reference], false);
            if (count($rows) !== 1) {
                return Status::Incomplete;
            }
            foreach (json_decode($rows[0]->posted_items, false, flags: JSON_THROW_ON_ERROR) as $item) {
                if (!$item instanceof stdClass || !is_int($item->pending_reversal_id ?? null) || !is_int($item->ledger_entry_id ?? null)) {
                    return Status::Incomplete;
                }
                if (isset($obligations[$item->pending_reversal_id]) || isset($entries[$item->ledger_entry_id])) {
                    return Status::Inconsistent;
                }
            }
        }
        return Status::RecordedItemsConsistent;
    }

    private function obligation(Connection $db, TenantId $tenant, int $accountId, int $id): ?stdClass
    {
        $rows = $db->select(<<<'SQL'
            SELECT p.status, p.original_ledger_entry_id, p.posted_reversal_entry_id, p.created_at, e.sequence
            FROM public.pending_reversals p
            LEFT JOIN public.agent_float_ledger_entries e
              ON e.tenant_id = p.tenant_id AND e.float_account_id = p.float_account_id AND e.id = p.posted_reversal_entry_id
            WHERE p.tenant_id = ? AND p.float_account_id = ? AND p.id = ?
            LIMIT 2
            SQL, [$tenant->value, $accountId, $id], false);
        return count($rows) === 1 ? $rows[0] : null;
    }

    private function createdAt(mixed $value): DateTimeImmutable
    {
        if (!is_string($value) || preg_match('/\A\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?(?:Z|[+-]\d{2}(?::?\d{2})?)\z/D', $value) !== 1) {
            throw new InvalidArgumentException('Expected a timestamp with its UTC offset.');
        }
        $instant = date_create_immutable($value);
        if ($instant === false || DateTimeImmutable::getLastErrors() !== false) {
            throw new InvalidArgumentException('Invalid recovery queue timestamp.');
        }
        return $instant;
    }
}
