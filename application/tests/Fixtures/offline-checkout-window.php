<?php

declare(strict_types=1);

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

// The synthetic registry adapter inspects link metadata on the caller's primary snapshot. No external ref leaves the database.
return static function (Connection $db,TenantId $tenant,int $deposit,?int $ref,string $status): bool {
    $rows = $db->select('SELECT id,usage_type,source_id,outcome FROM public.external_transaction_refs
        WHERE tenant_id=? AND (id=? OR (usage_type=? AND source_id=?)) LIMIT 2',
        [$tenant->value,$ref,'DEPOSIT_SUBMISSION',$deposit],false);
    if ($status === 'EXPIRED') {
        return $ref === null && $rows === [];
    }
    return count($rows) === 1 && (string) $rows[0]->id === (string) $ref && $rows[0]->usage_type === 'DEPOSIT_SUBMISSION'
        && (string) $rows[0]->source_id === (string) $deposit
        && $rows[0]->outcome === ($status === 'PAYMENT_NOT_FOUND' ? 'TERMINAL_FAILED' : 'ACTIVE');
};
