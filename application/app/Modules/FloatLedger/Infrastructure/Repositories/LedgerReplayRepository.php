<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\FloatLedger\Application\Contracts\ReservationSource;
use App\Modules\FloatLedger\Application\Contracts\ReservationSourceReader;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountIntegrityObservation;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountIntegrityStatus;
use App\Modules\FloatLedger\Domain\ValueObjects\ExposureConversion;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerReplayStatus;
use DomainException;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LogicException;
use OverflowException;
use PDO;
use PDOStatement;
use stdClass;
use PDOException;

/** Arithmetic readback of posted rows (database/03 §§3–4, domains/05 §7). */
final readonly class LedgerReplayRepository
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function inspect(int $accountId, int $maximumEntries): LedgerReplayStatus
    {
        $account = new FloatAccountKey($this->context->current(), $accountId);
        self::requireBudget($maximumEntries);

        // Use the same physical handle for the transaction check and the single-snapshot read.
        $pdo = $this->connection->getPdo();
        // In exception mode a false fetch denotes end-of-stream; driver failures throw.
        if ($pdo->getAttribute(PDO::ATTR_ERRMODE) !== PDO::ERRMODE_EXCEPTION) {
            throw new LogicException('Ledger replay requires PDO exception mode.');
        }
        if ($this->connection->transactionLevel() !== 0 || $pdo->inTransaction()) {
            throw new LogicException('Ledger replay requires a committed observation outside a transaction.');
        }
        return $this->replay($pdo, $account, $maximumEntries);
    }

    private static function requireBudget(int $limit): void
    {
        if ($limit < 1 || $limit === PHP_INT_MAX) {
            throw new InvalidArgumentException('A positive row budget with room for one lookahead is required.');
        }
    }

    /** Inspect posted arithmetic and all observed reservations within one read-only account snapshot. */
    public function inspectAccount(
        int $accountId,
        int $maximumEntries,
        int $maximumReservations,
        ?ReservationSourceReader $deposits = null,
        ?ReservationSourceReader $manualDeposits = null,
    ): AccountIntegrityObservation {
        $account = new FloatAccountKey($this->context->current(), $accountId);
        self::requireBudget($maximumEntries);
        self::requireBudget($maximumReservations);
        try {
            return (new TenantReadSnapshot($this->connection, $this->context))->run(
                function (Connection $primary, TenantId $tenant) use ($account, $maximumEntries, $maximumReservations, $deposits, $manualDeposits) {
                    $this->context->assertBinding($account->tenantId);
                    $replay = $this->replay($primary->getPdo(), $account, $maximumEntries);
                    if ($replay !== LedgerReplayStatus::Verified && $replay !== LedgerReplayStatus::Empty) {
                        return new AccountIntegrityObservation(match ($replay) {
                            LedgerReplayStatus::MissingAccount => AccountIntegrityStatus::MissingAccount,
                            LedgerReplayStatus::Incomplete => AccountIntegrityStatus::Incomplete,
                            default => AccountIntegrityStatus::Inconsistent,
                        });
                    }

                    return $this->reservations($tenant, $account->accountId, $maximumReservations, $deposits, $manualDeposits);
                },
            );
        } catch (PDOException) {
            $this->context->assertBinding($account->tenantId);
            return new AccountIntegrityObservation(AccountIntegrityStatus::Unavailable);
        } catch (DomainException|InvalidArgumentException|OverflowException) {
            $this->context->assertBinding($account->tenantId);
            return new AccountIntegrityObservation(AccountIntegrityStatus::Inconsistent);
        }
    }

    private function replay(PDO $pdo, FloatAccountKey $account, int $maximumEntries): LedgerReplayStatus
    {
        $statement = $pdo->prepare(<<<'SQL'
            SELECT a.currency AS account_currency, a.ledger_balance, a.last_sequence,
                   e.float_account_id AS entry_account_id, e.sequence, e.entry_type,
                   e.amount, e.balance_after, e.currency AS entry_currency
              FROM public.agent_float_accounts AS a
              LEFT JOIN public.agent_float_ledger_entries AS e
                ON e.tenant_id = a.tenant_id AND e.float_account_id = a.id
             WHERE a.tenant_id = ? AND a.id = ?
             ORDER BY e.sequence ASC
             LIMIT ?
            SQL);
        $statement->bindValue(1, $account->tenantId->value, PDO::PARAM_INT);
        $statement->bindValue(2, $account->accountId, PDO::PARAM_INT);
        $statement->bindValue(3, $maximumEntries + 1, PDO::PARAM_INT);

        $this->context->assertBinding($account->tenantId);
        $statement->execute();
        try {
            return $this->compare($statement, $account, $maximumEntries);
        } finally {
            $statement->closeCursor();
            $this->context->assertBinding($account->tenantId);
        }
    }

    private function compare(PDOStatement $rows, FloatAccountKey $account, int $maximumEntries): LedgerReplayStatus
    {
        $row = $rows->fetch(PDO::FETCH_OBJ);
        if ($row === false) {
            return LedgerReplayStatus::MissingAccount;
        }

        try {
            $balance = Money::fromWire(['amount' => $row->ledger_balance, 'currency' => $row->account_currency]);
            $lastSequence = self::nonnegativeInteger($row->last_sequence);
            if ($balance->toMinor() < 0) {
                return LedgerReplayStatus::Inconsistent;
            }

            if ($row->entry_account_id === null) {
                return $lastSequence === 0 && $balance->isZero() ? LedgerReplayStatus::Empty : LedgerReplayStatus::Inconsistent;
            }

            $previous = null;
            do {
                $sequence = self::nonnegativeInteger($row->sequence);
                if ($sequence > $lastSequence || $row->entry_currency !== $balance->currency()->value) {
                    return LedgerReplayStatus::Inconsistent;
                }
                if ($previous !== null && $previous->sequence === $maximumEntries) {
                    return $sequence === $maximumEntries + 1 ? LedgerReplayStatus::Incomplete : LedgerReplayStatus::Inconsistent;
                }
                $type = is_string($row->entry_type) ? LedgerEntryType::tryFrom($row->entry_type) : null;
                if ($type === null) {
                    return LedgerReplayStatus::Inconsistent;
                }

                $movement = new LedgerMovement(
                    $account, $sequence, $type,
                    Money::fromWire(['amount' => $row->amount, 'currency' => $row->entry_currency]),
                    Money::fromWire(['amount' => $row->balance_after, 'currency' => $row->entry_currency]),
                );
                $movement->assertFollows($previous);
                $previous = $movement;
                $row = $rows->fetch(PDO::FETCH_OBJ);
            } while ($row !== false);

            return $previous->sequence === $lastSequence && $previous->balanceAfter->equals($balance)
                ? LedgerReplayStatus::Verified : LedgerReplayStatus::Inconsistent;
        } catch (DomainException|InvalidArgumentException|OverflowException) {
            return LedgerReplayStatus::Inconsistent;
        }
    }

    private static function nonnegativeInteger(mixed $value): int
    {
        if (is_int($value) && $value >= 0) {
            return $value;
        }
        // PostgreSQL bigint may be returned as a decimal string; reject truncation and overflow.
        if (!is_string($value) || !ctype_digit($value) || (string) (int) $value !== $value) {
            throw new InvalidArgumentException('Invalid ledger sequence.');
        }
        return (int) $value;
    }

    private function reservations(TenantId $tenant, int $accountId, int $limit,
        ?ReservationSourceReader $deposits, ?ReservationSourceReader $manualDeposits): AccountIntegrityObservation
    {
        $account = $this->connection->selectOne(<<<'SQL'
            SELECT a.currency, a.ledger_balance, a.agent_id,
                   (SELECT COUNT(*) FROM public.agent_float_accounts other WHERE other.tenant_id = a.tenant_id
                    AND (other.id = a.id OR (other.agent_id = a.agent_id AND other.currency = a.currency))) AS account_count
            FROM public.agent_float_accounts a WHERE a.tenant_id = ? AND a.id = ?
            SQL, [$tenant->value, $accountId], false);
        $this->context->assertBinding($tenant);
        if ($account === null) {
            throw new LogicException('Account disappeared from a committed snapshot.');
        }
        if ((int) $account->account_count !== 1) {
            return new AccountIntegrityObservation(AccountIntegrityStatus::Inconsistent);
        }
        $balance = Money::fromWire(['currency' => $account->currency, 'amount' => $account->ledger_balance]);
        $agentId = self::positiveId($account->agent_id);
        $exposures = $this->connection->select(<<<'SQL'
            SELECT x.deposit_id, x.amount, x.released_amount, x.status,
                   (SELECT COUNT(*) FROM public.routing_exposures d
                    WHERE d.tenant_id = x.tenant_id AND d.deposit_id = x.deposit_id) AS source_count
            FROM public.routing_exposures x WHERE x.tenant_id = ? AND x.float_account_id = ?
            ORDER BY x.id LIMIT ?
            SQL, [$tenant->value, $accountId, $limit + 1], false);
        $this->context->assertBinding($tenant);
        if (count($exposures) > $limit) {
            return new AccountIntegrityObservation(AccountIntegrityStatus::Incomplete);
        }
        $holdLimit = $limit - count($exposures);
        $holds = $this->connection->select(<<<'SQL'
            SELECT h.source_type, h.source_id, h.amount, h.status, h.converted_ledger_entry_id,
                   e.currency AS entry_currency, e.amount AS entry_amount, e.entry_type, e.transaction_reference,
                   (SELECT COUNT(*) FROM public.float_holds d WHERE d.tenant_id = h.tenant_id
                    AND d.source_id = h.source_id AND d.source_type = h.source_type) AS source_count,
                   (SELECT COUNT(*) FROM public.float_holds d WHERE d.tenant_id = h.tenant_id
                    AND d.converted_ledger_entry_id = h.converted_ledger_entry_id) AS conversion_count
            FROM public.float_holds h LEFT JOIN public.agent_float_ledger_entries e
              ON e.tenant_id = h.tenant_id AND e.float_account_id = h.float_account_id AND e.id = h.converted_ledger_entry_id
            WHERE h.tenant_id = ? AND h.float_account_id = ? ORDER BY h.id LIMIT ?
            SQL, [$tenant->value, $accountId, $holdLimit + 1], false);
        $this->context->assertBinding($tenant);
        if (count($holds) > $holdLimit) {
            return new AccountIntegrityObservation(AccountIntegrityStatus::Incomplete);
        }

        $missingHold = $this->connection->selectOne(<<<'SQL'
            SELECT 1 FROM public.agent_float_ledger_entries e
            WHERE e.tenant_id = ? AND e.float_account_id = ? AND e.entry_type IN ('DEPOSIT_DEBIT','MANUAL_DEPOSIT_DEBIT')
              AND NOT EXISTS (SELECT 1 FROM public.float_holds h WHERE h.tenant_id = e.tenant_id
                  AND h.float_account_id = e.float_account_id AND h.status = 'CONVERTED' AND h.converted_ledger_entry_id = e.id)
            LIMIT 1
            SQL, [$tenant->value, $accountId], false);
        $this->context->assertBinding($tenant);
        if ($missingHold !== null) {
            return new AccountIntegrityObservation(AccountIntegrityStatus::Inconsistent);
        }

        $activeExposure = $activeHolds = Money::ofMinor(0, $balance->currency());
        $holdByDeposit = [];
        $exposureIds = [];
        $manualIds = [];
        $sources = [];
        foreach ($holds as $hold) {
            $sourceId = self::positiveId($hold->source_id);
            $reader = match ($hold->source_type) {
                'DEPOSIT' => $deposits,
                'MANUAL_DEPOSIT' => $manualDeposits,
                default => throw new DomainException('Unsupported hold source.'),
            };
            if ($reader === null) {
                return new AccountIntegrityObservation(AccountIntegrityStatus::Unavailable);
            }
            $source = $this->readSource($reader, $tenant, $hold->source_type, $sourceId, $agentId, $balance);
            $amount = Money::fromWire(['currency' => $account->currency, 'amount' => $hold->amount]);
            $this->checkHold($hold, $source, $amount);
            if ($hold->status === 'ACTIVE') {
                $activeHolds = $activeHolds->add($amount);
            }
            if ($hold->source_type === 'DEPOSIT') {
                $sources[$sourceId] = $source;
                $holdByDeposit[$sourceId] = $amount;
            } else {
                $manualIds[$sourceId] = true;
            }
        }

        foreach ($exposures as $exposure) {
            $depositId = self::positiveId($exposure->deposit_id);
            if ($deposits === null) {
                return new AccountIntegrityObservation(AccountIntegrityStatus::Unavailable);
            }
            $source = $sources[$depositId] ?? $this->readSource($deposits, $tenant, 'DEPOSIT', $depositId, $agentId, $balance);
            $amount = Money::fromWire(['currency' => $account->currency, 'amount' => $exposure->amount]);
            $released = Money::fromWire(['currency' => $account->currency, 'amount' => $exposure->released_amount]);
            $holdAmount = $holdByDeposit[$depositId] ?? null;
            if ((int) $exposure->source_count !== 1 || !$amount->equals($source->amount) || $released->toMinor() < 0
                || $released->compareTo($amount) > 0) {
                throw new DomainException('Invalid exposure source or released amount.');
            }
            if ($exposure->status === 'ACTIVE') {
                if ($holdAmount !== null || !$released->isZero()
                    || !in_array($source->status, ['AGENT_ASSIGNED', 'AWAITING_PAYMENT', 'PAYMENT_SUBMITTED'], true)) {
                    throw new DomainException('Active exposure conflicts with the source state.');
                }
                $activeExposure = $activeExposure->add($amount);
            } elseif (in_array($exposure->status, ['PARTIALLY_CONVERTED', 'CONVERTED_TO_HOLD'], true)) {
                if ($holdAmount === null) {
                    throw new DomainException('Missing hold for converted exposure.');
                }
                $split = ExposureConversion::between($amount, $holdAmount);
                if (!$split->released->equals($released) || ($exposure->status === 'PARTIALLY_CONVERTED') !== $released->isPositive()) {
                    throw new DomainException('Exposure conversion does not reconcile.');
                }
            } elseif ($exposure->status !== 'RELEASED' || $holdAmount !== null
                || !in_array($source->status, ['EXPIRED', 'PAYMENT_NOT_FOUND'], true)) {
                throw new DomainException('Unexpected exposure disposition.');
            }
            $exposureIds[$depositId] = true;
            unset($holdByDeposit[$depositId]);
        }
        if ($holdByDeposit !== []) {
            throw new DomainException('Routed hold has no exposure on its account.');
        }
        if ($deposits === null || $manualDeposits === null) {
            return new AccountIntegrityObservation(AccountIntegrityStatus::Unavailable);
        }
        // Missing reservations do not appear in the account tables. Check the owning modules in reverse.
        foreach ([[$deposits, $exposureIds], [$manualDeposits, $manualIds]] as [$owner, $observedIds]) {
            $requiredIds = $owner->requiredSourceIds($this->connection, $tenant, $agentId, $limit + 1);
            $this->context->assertBinding($tenant);
            if (count($requiredIds) > $limit) {
                return new AccountIntegrityObservation(AccountIntegrityStatus::Incomplete);
            }
            foreach ($requiredIds as $requiredId) {
                $id = self::positiveId($requiredId);
                if (!isset($observedIds[$id])) {
                    throw new DomainException('A source has missing or duplicate reservation evidence.');
                }
                unset($observedIds[$id]);
            }
            if ($observedIds !== []) {
                throw new DomainException('Reservation source missing from owner inventory.');
            }
        }
        return new AccountIntegrityObservation(AccountIntegrityStatus::Verified, new FloatBalance($balance, $activeExposure, $activeHolds));
    }

    private function readSource(ReservationSourceReader $reader, TenantId $tenant, string $type, int $id,
        int $agentId, Money $accountBalance): ReservationSource
    {
        $source = $reader->read($this->connection, $tenant, $id);
        $this->context->assertBinding($tenant);
        if ($source === null || $source->tenant !== $tenant || $source->type !== $type || $source->id !== $id
            || $source->agentId !== $agentId || $source->reference === '' || !$source->amount->isPositive()
            || $source->amount->currency() !== $accountBalance->currency()) {
            throw new DomainException('Reservation has no matching tenant, source, agent and currency.');
        }
        return $source;
    }

    private function checkHold(stdClass $hold, ReservationSource $source, Money $amount): void
    {
        if ((int) $hold->source_count !== 1 || !$amount->isPositive()
            || ($source->type === 'MANUAL_DEPOSIT' && !$source->amount->equals($amount))) {
            throw new DomainException('Invalid hold amount or duplicate source.');
        }

        if ($hold->status === 'CONVERTED') {
            $debit = Money::fromWire(['amount' => $hold->entry_amount, 'currency' => $hold->entry_currency]);
            $entryType = $source->type === 'DEPOSIT' ? 'DEPOSIT_DEBIT' : 'MANUAL_DEPOSIT_DEBIT';
            if ($source->status !== 'CONFIRMED' || $source->confirmedAmount?->equals($amount) !== true
                || $hold->entry_type !== $entryType || $hold->transaction_reference !== $source->reference
                || !$debit->equals($amount->negate()) || (int) $hold->conversion_count !== 1) {
                throw new DomainException('Converted hold does not match its finality debit.');
            }
            return;
        }
        $valid = match ($hold->status) {
            'ACTIVE' => in_array($source->status, ['PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING'], true)
                || ($source->type === 'MANUAL_DEPOSIT' && $source->status === 'HARD_HOLD_CREATED'),
            'RELEASED' => $source->status === 'FAILED_PROVIDER',
            default => false,
        };
        if (!$valid || $hold->converted_ledger_entry_id !== null) {
            throw new DomainException('Hold disposition conflicts with its source or ledger entry.');
        }
    }

    private static function positiveId(mixed $value): int
    {
        $id = self::nonnegativeInteger($value);
        if ($id === 0) {
            throw new InvalidArgumentException('Invalid account or source identifier.');
        }
        return $id;
    }
}
