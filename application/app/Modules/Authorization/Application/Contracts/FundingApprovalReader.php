<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface FundingApprovalReader
{
    /**
     * Current and earlier attempts, including wrong-subject or orphaned links.
     * @return list<\stdClass>|null
     */
    public function records(Connection $db, TenantId $tenant, int $requestId, ?int $linkedId): ?array;
}
