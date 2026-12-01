<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Closure;
use Illuminate\Database\Connection;

interface FundingReviewerAccess
{
    /**
     * @template T
     * @param Closure(Connection,TenantId): T $read
     * @return T|null
     */
    public function forFundingReviewer(TenantId $binding, string $realm, int $actorId, Closure $read): mixed;
}
