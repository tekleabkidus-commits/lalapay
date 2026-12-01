<?php

declare(strict_types=1);

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

/** Own leg observations from a replay-verified account in the CLI's immutable database. */
return static function (Connection $db, TenantId $tenant, int $agentId, int $accountId, DateTimeImmutable $cutoff): ?array {
    $rows = $db->select(<<<'SQL'
        SELECT e.sequence, e.entry_type, e.amount, e.balance_after, e.operation_reference, e.created_at,
               CASE WHEN e.sequence = 1 THEN '0.00' ELSE previous.balance_after END AS balance_before,
               t.reference, t.amount AS gross
        FROM public.agent_float_ledger_entries e
        LEFT JOIN public.agent_float_ledger_entries previous ON previous.tenant_id = e.tenant_id
          AND previous.float_account_id = e.float_account_id AND previous.sequence = e.sequence - 1
        LEFT JOIN public.float_transfers t ON t.tenant_id = e.tenant_id AND t.id = e.transfer_id
          AND t.status = 'POSTED' AND t.currency = e.currency
          AND ((e.entry_type = 'TRANSFER_OUT' AND t.out_entry_id = e.id AND t.source_agent_id = ? AND t.source_account_id = e.float_account_id)
            OR (e.entry_type = 'TRANSFER_IN' AND t.in_entry_id = e.id AND t.destination_agent_id = ? AND t.destination_account_id = e.float_account_id))
        WHERE e.tenant_id = ? AND e.float_account_id = ? AND e.currency = 'ETB' AND e.entry_type IN ('TRANSFER_IN','TRANSFER_OUT')
        ORDER BY e.sequence LIMIT 21
        SQL, [$agentId, $agentId, $tenant->value, $accountId], false);
    if (count($rows) > 20) {
        return null;
    }
    $legs = [];
    $prior = 0;
    foreach ($rows as $row) {
        $sequence = filter_var($row->sequence, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
        $at = StoredInstant::tryParse($row->created_at);
        $out = $row->entry_type === 'TRANSFER_OUT';
        if ($sequence === false || $sequence <= $prior || !$at || $at > $cutoff
            || !is_string($row->reference) || preg_match('/\AFT-[0-7][0-9A-HJKMNP-TV-Z]{25}\z/', $row->reference) !== 1
            || !is_string($row->gross) || $row->gross === '0.00' || preg_match('/\A(?:0|[1-9]\d{0,15})\.\d{2}\z/', $row->gross) !== 1
            || $row->amount !== ($out ? '-' : '').$row->gross || $row->operation_reference !== $row->reference.($out ? '-OUT' : '-IN')
            || isset($legs[$row->reference])) {
            return null;
        }
        $prior = $sequence;
        $legs[$row->reference] = ['reference' => $row->reference, 'sequence' => $sequence, 'movement' => $row->amount,
            'balanceBefore' => $row->balance_before, 'balanceAfter' => $row->balance_after, 'postedAt' => $at->setTimezone(new DateTimeZone('UTC'))->format('Y-m-d\TH:i:s.u\Z')];
    }
    return array_values($legs);
};
