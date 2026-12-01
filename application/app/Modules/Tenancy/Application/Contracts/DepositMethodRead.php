<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface DepositMethodRead
{
    public function enabledForDeposit(Connection $primary, TenantId $tenant, int $tenantMethodId): bool;
}
