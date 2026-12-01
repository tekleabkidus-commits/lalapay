<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\WithdrawalCreditEvidence as Evidence;
use App\Modules\FloatLedger\Application\Contracts\WithdrawalCreditReader;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LogicException;

/** Read-only FloatLedger owner read for ordinary and exception credit exclusivity. */
final readonly class WithdrawalCreditEffectReader implements WithdrawalCreditReader
{
    public function __construct(private TenantContext $context) {}

    public function journalIsUnposted(Connection $db, TenantId $tenant, int $journalId): bool
    {
        $this->context->assertBinding($tenant);
        if ($db->transactionLevel() !== 1 || !$db->getPdo()->inTransaction()) {
            throw new LogicException('Withdrawal effect observation requires an active primary snapshot.');
        }
        $rows = $db->select('SELECT id FROM public.agent_float_ledger_entries WHERE tenant_id=? AND provider_operation_id=? LIMIT 1',
            [$tenant->value,$journalId], false);
        $this->context->assertBinding($tenant);
        return $rows === [];
    }

    public function untouched(Connection $db, TenantId $tenant, string $reference, int $holdJournalId, int $actionJournalId): bool
    {
        $this->context->assertBinding($tenant);
        if ($db->transactionLevel() !== 1 || !$db->getPdo()->inTransaction()) {
            throw new LogicException('Withdrawal effect observation requires an active primary snapshot.');
        }
        $row = $db->selectOne(<<<'SQL'
            SELECT id FROM public.agent_float_ledger_entries
            WHERE tenant_id=? AND (transaction_reference=? OR provider_operation_id IN (?,?)) LIMIT 1
            SQL, [$tenant->value,$reference,$holdJournalId,$actionJournalId], false);
        $this->context->assertBinding($tenant);
        return $row === null;
    }

    public function inspect(
        Connection $db, TenantId $tenant, string $reference, int $agentId, int $successJournalId, Money $amount, DateTimeImmutable $finalizedAt,
        ?int $expectedFailedJournalId = null,
    ): Evidence {
        $this->context->assertBinding($tenant);
        if ($db->transactionLevel() !== 1 || !$db->getPdo()->inTransaction()) {
            throw new LogicException('Withdrawal credit observation requires an active primary snapshot.');
        }
        if ($agentId < 1 || $successJournalId < 1 || !$amount->isPositive() || trim($reference) === '') {
            throw new InvalidArgumentException('Incomplete expected withdrawal credit.');
        }

        $rows = $db->select(<<<'SQL'
            SELECT l.id, l.float_account_id, l.provider_operation_id, l.transaction_reference, l.entry_type, l.amount,
                   l.currency, l.reversal_of, l.transfer_id, l.created_at, a.agent_id, a.currency AS account_currency,
                   (SELECT COUNT(*) FROM public.agent_float_accounts unique_account
                    WHERE unique_account.tenant_id = a.tenant_id AND unique_account.agent_id = a.agent_id) AS agent_accounts
            FROM public.agent_float_ledger_entries l LEFT JOIN public.agent_float_accounts a
              ON a.tenant_id = l.tenant_id AND a.id = l.float_account_id
            WHERE l.tenant_id = ? AND (l.provider_operation_id = ? OR l.provider_operation_id = ? OR
               (l.transaction_reference = ? AND l.entry_type IN ('WITHDRAWAL_CREDIT','WITHDRAWAL_EXCEPTION_CREDIT')))
            LIMIT 2
            SQL, [$tenant->value, $successJournalId, $expectedFailedJournalId, $reference], false);
        $this->context->assertBinding($tenant);
        $entry = $rows[0] ?? null;
        if (count($rows) !== 1 || $entry === null || $entry->transaction_reference !== $reference
            || !self::positiveId($entry->id) || !self::positiveId($entry->float_account_id)
            || !self::positiveId($entry->agent_id) || (int) $entry->agent_id !== $agentId
            || !in_array($entry->agent_accounts, [1, '1'], true)
            || $entry->account_currency !== $amount->currency()->value
            || StoredInstant::parse($entry->created_at) != $finalizedAt
            || $entry->reversal_of !== null || $entry->transfer_id !== null
            || !Money::fromWire(['amount' => $entry->amount, 'currency' => $entry->currency])->equals($amount)) {
            return Evidence::Inconsistent;
        }

        if ($entry->entry_type === 'WITHDRAWAL_CREDIT') {
            return self::positiveId($entry->provider_operation_id) && (int) $entry->provider_operation_id === $successJournalId
                ? Evidence::Normal : Evidence::Inconsistent;
        }
        if ($entry->entry_type !== 'WITHDRAWAL_EXCEPTION_CREDIT') {
            return Evidence::Inconsistent;
        }
        if ($entry->provider_operation_id === null) {
            return Evidence::ExceptionWithoutPriorJournal;
        }

        if (!self::positiveId($entry->provider_operation_id) || (int) $entry->provider_operation_id === $successJournalId) {
            return Evidence::Inconsistent;
        }
        if ($expectedFailedJournalId === null) {
            return Evidence::ExceptionWithPriorJournal;
        }

        return (int) $entry->provider_operation_id === $expectedFailedJournalId
            ? Evidence::ExceptionWithMatchedPriorJournal : Evidence::Inconsistent;
    }

    private static function positiveId(mixed $id): bool
    {
        return (is_int($id) || (is_string($id) && (string) (int) $id === $id)) && (int) $id > 0;
    }
}
