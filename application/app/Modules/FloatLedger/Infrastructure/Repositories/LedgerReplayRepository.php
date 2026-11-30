<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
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

/** Arithmetic readback of posted rows (database/03 §§3–4, domains/05 §7). */
final readonly class LedgerReplayRepository
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function inspect(int $accountId, int $maximumEntries): LedgerReplayStatus
    {
        $account = new FloatAccountKey($this->context->current(), $accountId);
        if ($maximumEntries < 1 || $maximumEntries === PHP_INT_MAX) {
            throw new InvalidArgumentException('Replay requires a positive row budget with room for one lookahead.');
        }

        // Use the same physical handle for the transaction check and the single-snapshot read.
        $pdo = $this->connection->getPdo();
        // In exception mode a false fetch denotes end-of-stream; driver failures throw.
        if ($pdo->getAttribute(PDO::ATTR_ERRMODE) !== PDO::ERRMODE_EXCEPTION) {
            throw new LogicException('Ledger replay requires PDO exception mode.');
        }
        if ($this->connection->transactionLevel() !== 0 || $pdo->inTransaction()) {
            throw new LogicException('Ledger replay requires a committed observation outside a transaction.');
        }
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
}
