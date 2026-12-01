<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;

final readonly class AgentDailyAmountOverrides
{
    public function __construct(
        public TenantId $tenant,
        public int $agentId,
        public ?int $methodId,
        public AgentDailyAmountLimitKey $key,
        public ?Money $method,
        public ?Money $general,
    ) {}
}
