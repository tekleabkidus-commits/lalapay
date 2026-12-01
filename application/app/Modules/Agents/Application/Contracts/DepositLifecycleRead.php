<?php

declare(strict_types=1);

namespace App\Modules\Agents\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface DepositLifecycleRead
{
    public function permitsNewDeposit(Connection $primary, TenantId $tenant, int $agentId): bool;
}
