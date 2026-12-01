<?php

declare(strict_types=1);

namespace App\Modules\Agents\Domain\ValueObjects;

enum AgentStatus: string
{
    case Pending = 'PENDING';
    case Active = 'ACTIVE';
    case Suspended = 'SUSPENDED';
    case Blocked = 'BLOCKED';
    case RiskFrozen = 'RISK_FROZEN';
}
