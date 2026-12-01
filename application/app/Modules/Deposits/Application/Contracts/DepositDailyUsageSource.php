<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface DepositDailyUsageSource
{
    public function readOnPrimary(Connection $primary, TenantId $tenant, int $agentId, string $capDay, int $maximumRows): DepositDailyUsage;

    /** @return list<int> Bounded inventory with accepted upward confirmation, including later provider failure. */
    public function acceptedUpwardIds(Connection $primary, TenantId $tenant, int $agentId, int $maximumRows): array;
}
