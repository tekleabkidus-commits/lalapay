<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\FundingPostingReader;
use DateTimeImmutable;
use Illuminate\Database\Connection;

/** The permanent FFR operation reference and the workflow's unique entry id must resolve to exactly one effect. */
final readonly class FundingPostingObservation implements FundingPostingReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function agrees(
        Connection $db, TenantId $tenant, int $agentId, string $reference, string $kind, Money $amount,
        ?int $ledgerId, ?int $decider, ?DateTimeImmutable $executedAt,
    ): bool {
        $this->snapshot->assertActive($db, $tenant);
        $permanent = 'FFR-'.$reference;
        $rows = $db->select(<<<'SQL'
            SELECT e.id, e.operation_reference, e.entry_type, e.amount, e.currency, e.actor_type, e.actor_id,
                   e.created_at, e.transaction_reference, e.provider_operation_id, e.transfer_id, e.reversal_of,
                   a.agent_id, a.currency AS account_currency,
                   (SELECT COUNT(*) FROM public.agent_float_accounts x WHERE x.tenant_id=a.tenant_id AND x.agent_id=a.agent_id) AS accounts
            FROM public.agent_float_ledger_entries e LEFT JOIN public.agent_float_accounts a
              ON a.tenant_id=e.tenant_id AND a.id=e.float_account_id
            WHERE e.tenant_id=? AND (e.operation_reference=? OR e.id=?) LIMIT 2
            SQL, [$tenant->value, $permanent, $ledgerId], false);
        $this->snapshot->assertActive($db, $tenant);
        if ($ledgerId === null) {
            return $rows === [] && $executedAt === null;
        }
        $entry = $rows[0] ?? null;
        if (count($rows) !== 1 || $entry === null || $executedAt === null || $decider === null) {
            return false;
        }
        return (string) $entry->id === (string) $ledgerId && $entry->operation_reference === $permanent
            && (string) $entry->agent_id === (string) $agentId && (string) $entry->accounts === '1'
            && $entry->account_currency === $amount->currency()->value && $entry->actor_type === 'TENANT_USER'
            && (string) $entry->actor_id === (string) $decider && $entry->transaction_reference === null
            && $entry->reversal_of === null && $entry->transfer_id === null && $entry->provider_operation_id === null
            && StoredInstant::parse($entry->created_at) == $executedAt
            && $entry->entry_type === ($kind === 'CASHOUT' ? 'ADMIN_DEDUCTION' : 'ADMIN_TOPUP')
            && Money::fromWire(['amount' => $entry->amount, 'currency' => $entry->currency])
                ->equals($kind === 'CASHOUT' ? $amount->negate() : $amount);
    }
}
