<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use stdClass;
use Illuminate\Database\Connection;

final readonly class WithdrawalCheckoutReader
{
    public function __construct(private TenantContext $context) {}

    /** @return list<stdClass>|null A disputed session association is unavailable. */
    public function forSession(Connection $primary, TenantId $tenant, int $sessionId): ?array
    {
        $this->context->assertBinding($tenant);
        $rows = $primary->select(<<<'SQL'
            SELECT 'WITHDRAWAL' AS direction, id, tenant_id, integration_id, player_ref_id, currency, status,
                amount AS amount, created_at, updated_at FROM public.withdrawal_requests
            WHERE tenant_id = ? AND checkout_session_id = ? LIMIT 2
            SQL, [$tenant->value, $sessionId], false);
        $this->context->assertBinding($tenant);
        return count($rows) <= 1 ? array_values($rows) : null;
    }
}
