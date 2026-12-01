<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Offline decision on already-loaded tenant/account/method scoped deposit_daily_amount values. */
final readonly class DepositDailyLimit
{
    private function __construct(public DepositDailyLimitSource $source, public Money $bound) {}

    /** Null is absent. The effective candidate values must be loaded under the deciding locks. */
    public static function resolve(
        ?Money $agentMethod,
        ?Money $agent,
        ?Money $tenantMethod,
        ?Money $tenant,
        ?Money $saasMethod,
        ?Money $saas,
    ): ?self {
        $candidates = [
            [DepositDailyLimitSource::AgentMethod, $agentMethod],
            [DepositDailyLimitSource::Agent, $agent],
            [DepositDailyLimitSource::TenantMethod, $tenantMethod],
            [DepositDailyLimitSource::Tenant, $tenant],
            [DepositDailyLimitSource::SaasMethod, $saasMethod],
            [DepositDailyLimitSource::Saas, $saas],
        ];
        foreach ($candidates as [$source, $value]) {
            if ($value === null) {
                continue;
            }
            if (!$value->currency()->isEnabled() || $value->toMinor() < 0) {
                throw new DomainException('Invalid deposit daily amount limit.');
            }

            return new self($source, $value);
        }

        return null;
    }
}
