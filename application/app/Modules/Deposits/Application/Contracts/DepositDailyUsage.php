<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;

/** Observed deposit contribution to the account's daily amount and assignment count. */
final readonly class DepositDailyUsage
{
    public function __construct(
        public TenantId $tenant,
        public int $agentId,
        public string $capDay,
        public Money $retainedAmount,
        public int $assignmentCount,
    ) {}
}
