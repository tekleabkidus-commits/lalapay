<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\RoutedDebitEvidence as Evidence;
use App\Modules\FloatLedger\Application\Contracts\RoutedDebitReader;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LogicException;

final readonly class RoutedDepositDebitReader implements RoutedDebitReader
{
    public function __construct(private TenantContext $context) {}

    public function inspect(Connection $db, TenantId $tenant, int $depositId, string $reference, int $agentId, int $journalId, Money $amount, ?DateTimeImmutable $finalizedAt): Evidence
    {
        $this->context->assertBinding($tenant);
        if ($db->transactionLevel() !== 1 || !$db->getPdo()->inTransaction()) {
            throw new LogicException('Routed debit observation requires an active primary snapshot.');
        }
        if (min($depositId, $agentId, $journalId) < 1 || !$amount->isPositive() || trim($reference) === '') {
            throw new InvalidArgumentException('Incomplete expected deposit effect.');
        }
        $entries = $db->select(<<<'SQL'
            SELECT id, float_account_id, provider_operation_id, transaction_reference, entry_type, amount, currency, reversal_of, transfer_id, created_at
            FROM public.agent_float_ledger_entries WHERE tenant_id = ?
              AND (provider_operation_id = ? OR (transaction_reference = ? AND entry_type = 'DEPOSIT_DEBIT')) LIMIT 2
            SQL, [$tenant->value, $journalId, $reference], false);
        $this->context->assertBinding($tenant);
        if (count($entries) > 1) {
            return Evidence::Inconsistent;
        }
        $entry = $entries[0] ?? null;
        $holds = $db->select(<<<'SQL'
            SELECT h.source_type, h.source_id, h.float_account_id, h.amount, h.status, h.converted_ledger_entry_id,
                   a.agent_id, a.currency
            FROM public.float_holds h LEFT JOIN public.agent_float_accounts a
              ON a.tenant_id = h.tenant_id AND a.id = h.float_account_id
            WHERE h.tenant_id = ? AND ((h.source_type = 'DEPOSIT' AND h.source_id = ?) OR h.converted_ledger_entry_id = ?) LIMIT 2
            SQL, [$tenant->value, $depositId, $entry?->id], false);
        $this->context->assertBinding($tenant);
        if (count($holds) !== 1) {
            return Evidence::Inconsistent;
        }
        $hold = $holds[0];
        if ($hold->source_type !== 'DEPOSIT' || (string) $hold->source_id !== (string) $depositId
            || (string) $hold->agent_id !== (string) $agentId || !self::positiveId($hold->float_account_id)
            || !Money::fromWire(['amount' => $hold->amount, 'currency' => $hold->currency])->equals($amount)) {
            return Evidence::Inconsistent;
        }
        if ($entry === null) {
            if ($hold->converted_ledger_entry_id !== null) {
                return Evidence::Inconsistent;
            }
            return match ($hold->status) {
                'ACTIVE' => Evidence::ActiveHold,
                'RELEASED' => Evidence::ReleasedHold,
                default => Evidence::Inconsistent,
            };
        }
        return $finalizedAt !== null && StoredInstant::parse($entry->created_at) == $finalizedAt
            && $hold->status === 'CONVERTED' && self::positiveId($entry->id)
            && (string) $hold->converted_ledger_entry_id === (string) $entry->id
            && (string) $hold->float_account_id === (string) $entry->float_account_id
            && $entry->entry_type === 'DEPOSIT_DEBIT' && $entry->transaction_reference === $reference
            && (string) $entry->provider_operation_id === (string) $journalId && $entry->reversal_of === null && $entry->transfer_id === null
            && Money::fromWire(['amount' => $entry->amount, 'currency' => $entry->currency])->equals($amount->negate())
            ? Evidence::ConvertedDebit : Evidence::Inconsistent;
    }

    private static function positiveId(mixed $id): bool
    {
        return (is_int($id) || (is_string($id) && (string) (int) $id === $id)) && (int) $id > 0;
    }
}
