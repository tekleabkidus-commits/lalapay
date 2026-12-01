<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

/** Provenance of one independently resolved deposit_daily_amount input (domains/24 §3). */
enum DepositDailyLimitSource
{
    case AgentMethod;
    case Agent;
    case TenantMethod;
    case Tenant;
    case SaasMethod;
    case Saas;
}
