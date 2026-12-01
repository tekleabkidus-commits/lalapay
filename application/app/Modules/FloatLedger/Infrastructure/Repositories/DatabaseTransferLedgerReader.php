<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\TransferLedgerReader;
use Illuminate\Database\Connection;

final readonly class DatabaseTransferLedgerReader implements TransferLedgerReader
{
    public function __construct(private TenantContext $context) {}

    public function entries(Connection $connection, TenantId $tenant, int $limit): array
    {
        $this->context->assertBinding($tenant);
        if ($limit < 1) {
            throw new \InvalidArgumentException('Observation limit must be positive.');
        }
        $rows = $connection->select(<<<'SQL'
            SELECT e.id, e.transfer_id, e.float_account_id, e.entry_type, e.amount, e.currency,
                   e.operation_reference, e.transaction_reference, e.provider_operation_id, e.reversal_of, e.created_at
            FROM public.agent_float_ledger_entries e
            WHERE e.tenant_id = ? AND (e.transfer_id IS NOT NULL OR e.entry_type IN ('TRANSFER_OUT','TRANSFER_IN')
                OR e.operation_reference LIKE 'FT-%-OUT' OR e.operation_reference LIKE 'FT-%-IN')
            ORDER BY e.id LIMIT ?
            SQL, [$tenant->value, $limit], false);
        $this->context->assertBinding($tenant);
        return $rows;
    }

    public function accounts(Connection $connection, TenantId $tenant, array $ids): array
    {
        $this->context->assertBinding($tenant);
        $rows = [];
        // Bound the number of SQL parameters independently of the tenant observation budget.
        foreach (array_chunk($ids, 250) as $chunk) {
            $accounts = $connection->table('public.agent_float_accounts')->useWritePdo()
                ->where('tenant_id', $tenant->value)->whereIn('id', $chunk)
                ->limit(count($chunk) + 1)->get(['id','agent_id','currency']);
            $this->context->assertBinding($tenant);
            foreach ($accounts as $account) {
                $rows[] = $account;
            }
        }
        return $rows;
    }
}
