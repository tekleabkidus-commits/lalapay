<?php

declare(strict_types=1);

namespace App\Modules\FloatTransfers\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\Authorization\Application\Contracts\TransferApprovalReader;
use App\Modules\FloatLedger\Application\Contracts\TransferLedgerReader;
use App\Modules\FloatTransfers\Domain\ValueObjects\TransferPairStatus;
use DateTimeImmutable;
use DomainException;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use OverflowException;
use stdClass;

/** Checks both directions of the database/03 §12B relationship in one committed tenant snapshot. */
final readonly class TransferPairIntegrityRepository
{
    public function __construct(
        private TenantReadSnapshot $snapshot,
        private TransferLedgerReader $ledger,
        private TransferApprovalReader $approvals,
        private string $approvalResourceType,
    ) {
        if (trim($approvalResourceType) === '') {
            throw new InvalidArgumentException('The approval owner must supply the transfer resource discriminator.');
        }
    }

    public function inspect(int $maximumRows): TransferPairStatus
    {
        if ($maximumRows < 1 || $maximumRows === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected a positive row budget with room for lookahead.');
        }

        return $this->snapshot->run(function (Connection $connection, TenantId $tenant) use ($maximumRows): TransferPairStatus {
            $limit = $maximumRows + 1;
            $transfers = $connection->select(<<<'SQL'
                SELECT id, reference, kind, status, source_agent_id, source_account_id,
                       destination_agent_id, destination_account_id, currency, amount,
                       out_entry_id, in_entry_id, correction_of_transfer_id, confirmed_at, completed_at,
                       dual_approval_request_id, payload_hash, actor_staff_id, created_by_actor_type, actor_agent_id,
                       reason, evidence_refs
                FROM public.float_transfers WHERE tenant_id = ? ORDER BY id LIMIT ?
                SQL, [$tenant->value, $limit], false);
            if (count($transfers) > $maximumRows) {
                return TransferPairStatus::Incomplete;
            }
            $entries = $this->ledger->entries($connection, $tenant, $limit);
            if (count($entries) > $maximumRows) {
                return TransferPairStatus::Incomplete;
            }
            $approvals = [];
            foreach ($transfers as $transfer) {
                if ($transfer->kind === 'CORRECTION' && $transfer->dual_approval_request_id !== null) {
                    $approvals = $this->approvals->approvals($connection, $tenant, $limit);
                    break;
                }
            }
            if (count($approvals) > $maximumRows) {
                return TransferPairStatus::Incomplete;
            }

            try {
                $accountIds = [];
                foreach ($transfers as $transfer) {
                    $accountIds[$this->id($transfer->source_account_id)] = true;
                    $accountIds[$this->id($transfer->destination_account_id)] = true;
                }
                $accounts = $this->ledger->accounts($connection, $tenant, array_keys($accountIds));
                $this->verify($this->index($transfers), $this->index($entries), $this->index($approvals), $this->index($accounts));
            } catch (DomainException|InvalidArgumentException|OverflowException) {
                return TransferPairStatus::Inconsistent;
            }
            return $transfers === [] ? TransferPairStatus::Empty : TransferPairStatus::Verified;
        });
    }

    /**
     * @param array<array-key, stdClass> $rows
     * @return array<int, stdClass>
     */
    private function index(array $rows): array
    {
        $indexed = [];
        foreach ($rows as $row) {
            $id = $this->id($row->id);
            if (isset($indexed[$id])) {
                throw new DomainException('Duplicate persisted identity.');
            }
            $indexed[$id] = $row;
        }
        return $indexed;
    }

    private function id(mixed $value): int
    {
        if (!(is_int($value) || (is_string($value) && (string) (int) $value === $value)) || (int) $value <= 0) {
            throw new DomainException('Expected a positive bigint identity.');
        }
        return (int) $value;
    }

    /** @param array<int, stdClass> $transfers
     * @param array<int, stdClass> $entries
     * @param array<int, stdClass> $approvals
     * @param array<int, stdClass> $accounts
     */
    private function verify(array $transfers, array $entries, array $approvals, array $accounts): void
    {
        $references = [];
        $consumed = [];
        $corrections = [];
        foreach ($transfers as $id => $transfer) {
            $ref = $transfer->reference;
            if (!is_string($ref) || preg_match('/\AFT-[0-7][0-9A-HJKMNP-TV-Z]{25}\z/', $ref) !== 1
                || isset($references[$ref])) {
                throw new DomainException('Invalid or duplicate transfer reference.');
            }
            $references[$ref] = true;
            $amount = Money::fromWire(['amount' => $transfer->amount, 'currency' => $transfer->currency]);
            if (!$amount->isPositive() || $this->id($transfer->source_account_id) === $this->id($transfer->destination_account_id)
                || $this->id($transfer->source_agent_id) === $this->id($transfer->destination_agent_id)) {
                throw new DomainException('Invalid transfer amount or identical parties.');
            }

            $this->verifyAccount($accounts[$this->id($transfer->source_account_id)] ?? null, $transfer->source_agent_id, $amount);
            $this->verifyAccount($accounts[$this->id($transfer->destination_account_id)] ?? null, $transfer->destination_agent_id, $amount);

            $admittedAt = $completedAt = null;
            if ($transfer->status === 'POSTED') {
                $admittedAt = StoredInstant::tryParse($transfer->confirmed_at);
                $completedAt = StoredInstant::tryParse($transfer->completed_at);
                if ($admittedAt === null || $completedAt === null || $completedAt < $admittedAt) {
                    throw new DomainException('Posted transfer must complete at or after its admitted instant.');
                }
            }

            if ($transfer->kind === 'CORRECTION') {
                $originalId = $this->id($transfer->correction_of_transfer_id);
                $original = $transfers[$originalId] ?? null;
                $this->verifyCorrection($transfer, $amount, $original, $approvals, $admittedAt, $completedAt);
                if (in_array($transfer->status, ['DRAFT','APPROVAL_PENDING','APPROVED','POSTED'], true)) {
                    if (isset($corrections[$originalId])) {
                        throw new DomainException('Another open or posted correction targets this original.');
                    }
                    $corrections[$originalId] = true;
                }
            } elseif ($transfer->kind !== 'PARENT_TO_CHILD' || $transfer->correction_of_transfer_id !== null
                || $transfer->created_by_actor_type !== 'AGENT' || $transfer->actor_staff_id !== null
                || $this->id($transfer->actor_agent_id) !== $this->id($transfer->source_agent_id)
                || $transfer->dual_approval_request_id !== null || in_array($transfer->status, ['APPROVED','APPROVAL_PENDING'], true)) {
                throw new DomainException('Invalid normal transfer relationship.');
            }

            if ($admittedAt !== null) {
                $out = $this->id($transfer->out_entry_id);
                $in = $this->id($transfer->in_entry_id);
                $this->verifyLeg($entries[$out] ?? null, $id, $transfer->source_account_id,
                    'TRANSFER_OUT', $amount->negate(), $ref.'-OUT', $admittedAt);
                $this->verifyLeg($entries[$in] ?? null, $id, $transfer->destination_account_id,
                    'TRANSFER_IN', $amount, $ref.'-IN', $admittedAt);
                $consumed[$out] = $consumed[$in] = true;
            } elseif (!in_array($transfer->status, ['DRAFT','APPROVAL_PENDING','APPROVED','REJECTED','WITHDRAWN','SUPERSEDED'], true)
                || $transfer->in_entry_id !== null || $transfer->out_entry_id !== null || $transfer->completed_at !== null) {
                throw new DomainException('Invalid unposted transfer.');
            }
        }
        foreach (array_diff_key($entries, $consumed) as $entry) {
            if ($entry->transfer_id !== null || in_array($entry->entry_type, ['TRANSFER_OUT','TRANSFER_IN'], true)
                || (is_string($entry->operation_reference) && preg_match('/\AFT-[0-7][0-9A-HJKMNP-TV-Z]{25}-(?:OUT|IN)\z/',
                    $entry->operation_reference) === 1)) {
                throw new DomainException('Unpaired or wrongly attributed transfer entry.');
            }
        }
    }

    private function verifyAccount(?stdClass $account, mixed $agentId, Money $amount): void
    {
        if ($account === null || $this->id($account->agent_id) !== $this->id($agentId)
            || $account->currency !== $amount->currency()->value) {
            throw new DomainException('Transfer parties require matching tenant accounts and currency.');
        }
    }

    private function verifyLeg(?stdClass $leg, int $transfer, mixed $account, string $type,
        Money $expected, string $operationReference, DateTimeImmutable $admittedAt): void
    {
        if ($leg === null || $this->id($leg->transfer_id) !== $transfer
            || $leg->entry_type !== $type || $leg->operation_reference !== $operationReference
            || $this->id($leg->float_account_id) !== $this->id($account)
            || $leg->transaction_reference !== null || $leg->provider_operation_id !== null || $leg->reversal_of !== null
            || StoredInstant::tryParse($leg->created_at) != $admittedAt
            || !$expected->equals(Money::fromWire(['amount' => $leg->amount, 'currency' => $leg->currency]))) {
            throw new DomainException('Invalid posted transfer leg.');
        }
    }

    /** @param array<int, stdClass> $approvals */
    private function verifyCorrection(
        stdClass $correction, Money $amount, ?stdClass $original, array $approvals,
        ?DateTimeImmutable $admittedAt, ?DateTimeImmutable $completedAt,
    ): void {
        $makerId = $this->id($correction->actor_staff_id);
        $evidence = is_string($correction->evidence_refs) ? json_decode($correction->evidence_refs) : null;
        if ($correction->created_by_actor_type !== 'TENANT_USER' || $correction->actor_agent_id !== null
            || !is_string($correction->reason) || trim($correction->reason) === ''
            || !is_array($evidence) || $evidence === []) {
            throw new DomainException('Correction requires a staff actor, reason and evidence references.');
        }
        if ($original === null || $original->kind !== 'PARENT_TO_CHILD' || $original->status !== 'POSTED'
            || $this->id($original->source_account_id) !== $this->id($correction->destination_account_id)
            || $this->id($original->destination_account_id) !== $this->id($correction->source_account_id)
            || $this->id($original->source_agent_id) !== $this->id($correction->destination_agent_id)
            || $this->id($original->destination_agent_id) !== $this->id($correction->source_agent_id)
            || !$amount->equals(Money::fromWire(['amount' => $original->amount, 'currency' => $original->currency]))) {
            throw new DomainException('Correction does not return the entire original transfer.');
        }

        if ($correction->dual_approval_request_id === null
            && in_array($correction->status, ['DRAFT','REJECTED','SUPERSEDED','WITHDRAWN'], true)) {
            return;
        }

        $approval = $approvals[$this->id($correction->dual_approval_request_id)] ?? null;
        $allowed = match ($correction->status) {
            'APPROVAL_PENDING' => ['PENDING'],
            'APPROVED' => ['APPROVED'],
            'POSTED' => ['EXECUTED'],
            'REJECTED','SUPERSEDED','WITHDRAWN' => ['REJECTED','EXPIRED'],
            default => [],
        };
        if ($approval === null || !in_array($approval->status, $allowed, true)
            || $approval->resource_type !== $this->approvalResourceType
            || $this->id($approval->resource_id) !== $this->id($correction->id)
            || $this->id($approval->initiated_by) !== $makerId
            || !is_string($correction->payload_hash) || preg_match('/\A[a-f0-9]{64}\z/', $correction->payload_hash) !== 1
            || $approval->payload_hash !== $correction->payload_hash) {
            throw new DomainException('Correction approval does not match the transfer, payload and state.');
        }
        if (in_array($approval->status, ['APPROVED','EXECUTED'], true)) {
            if ($this->id($approval->approved_by) === $this->id($approval->initiated_by)) {
                throw new DomainException('Correction requires a distinct checker.');
            }
            $createdAt = StoredInstant::tryParse($approval->created_at);
            $decidedAt = StoredInstant::tryParse($approval->decided_at);
            $executedAt = StoredInstant::tryParse($approval->executed_at);
            if ($createdAt === null || $decidedAt === null || $decidedAt < $createdAt
                || ($approval->status === 'EXECUTED' ? $executedAt === null || $executedAt < $decidedAt : $approval->executed_at !== null)) {
                throw new DomainException('Correction approval has inconsistent decision or execution evidence.');
            }
            if ($approval->status === 'EXECUTED' && ($admittedAt === null || $completedAt === null
                || $decidedAt > $admittedAt || $executedAt < $admittedAt || $executedAt > $completedAt)) {
                throw new DomainException('Correction approval must precede and be consumed within the posting interval.');
            }
        }
    }
}
