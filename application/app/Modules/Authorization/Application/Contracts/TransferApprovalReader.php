<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface TransferApprovalReader
{
    /** @return array<array-key, \stdClass> Correction approval rows from the caller's tenant snapshot. */
    public function approvals(Connection $connection, TenantId $tenant, int $limit): array;
}
