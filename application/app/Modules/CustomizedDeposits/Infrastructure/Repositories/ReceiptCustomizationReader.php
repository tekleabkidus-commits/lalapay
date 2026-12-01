<?php

declare(strict_types=1);

namespace App\Modules\CustomizedDeposits\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

/** Compare a receipt with its immutable Flow 3/4 customization evidence on the same tenant snapshot. */
final readonly class ReceiptCustomizationReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function matches(Connection $db, TenantId $tenant, int $depositId, int $agentId, string $kind, Money $original, Money $credited): bool
    {
        $this->snapshot->assertActive($db, $tenant);
        $rows = $db->select(<<<'SQL'
            SELECT agent_id, customization_type, requested_amount, confirmed_amount FROM public.deposit_customization_metadata
            WHERE tenant_id=? AND deposit_id=? LIMIT 2
            SQL, [$tenant->value, $depositId], false);
        return count($rows) === 1 && (string) $rows[0]->agent_id === (string) $agentId && $rows[0]->customization_type === $kind
            && $rows[0]->requested_amount === $original->toString() && $rows[0]->confirmed_amount === $credited->toString();
    }
}
