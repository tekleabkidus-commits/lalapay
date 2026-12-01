<?php

declare(strict_types=1);

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

// Only the owner facts needed for a submitted/closed synthetic window are projected.
return static function (Connection $db,TenantId $tenant,int $deposit,int $agent,string $reference,string $amount,string $status): bool {
    $rows = $db->select(<<<'SQL'
        SELECT e.status,e.amount,e.released_amount,a.agent_id,a.currency FROM public.routing_exposures e
        LEFT JOIN public.agent_float_accounts a ON a.tenant_id=e.tenant_id AND a.id=e.float_account_id
        WHERE e.tenant_id=? AND e.deposit_id=?
        AND NOT EXISTS (SELECT 1 FROM public.float_holds h WHERE h.tenant_id=e.tenant_id AND h.source_type='DEPOSIT' AND h.source_id=e.deposit_id)
        AND NOT EXISTS (SELECT 1 FROM public.agent_float_ledger_entries l WHERE l.tenant_id=e.tenant_id AND l.transaction_reference=?)
        AND NOT EXISTS (SELECT 1 FROM public.provider_operations p WHERE p.tenant_id=e.tenant_id AND p.transaction_ref=? AND p.operation_type='creditPlayer')
        LIMIT 2
        SQL,[$tenant->value,$deposit,$reference,$reference],false);
    if (count($rows) !== 1 || $rows[0]->amount !== $amount || (string) $rows[0]->agent_id !== (string) $agent || $rows[0]->currency !== 'ETB') {
        return false;
    }
    try {
        $released = Money::fromWire(['amount'=>$rows[0]->released_amount,'currency'=>'ETB']);
        $original = Money::fromWire(['amount'=>$amount,'currency'=>'ETB']);
    } catch (InvalidArgumentException) {
        return false;
    }
    return $status === 'PAYMENT_SUBMITTED'
        ? $rows[0]->status === 'ACTIVE' && $released->isZero()
        : $rows[0]->status === 'RELEASED' && $released->toMinor() >= 0 && $released->compareTo($original) <= 0;
};
