<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\Rules\ActivationReadiness;
use App\Modules\Tenancy\Domain\Rules\OffboardingReadiness;
use PHPUnit\Framework\TestCase;

final class TenantLifecycleReadinessTest extends TestCase
{
    public function test_activation_checks_each_core_permission_for_two_distinct_eligible_holders(): void
    {
        $tenant = TenantId::fromInt(7);
        $holders = [
            'deposits.resolve_on_behalf_confirm' => [2, 5],
            'withdrawals.resolve_frozen_paid' => [2, 5],
            'withdrawals.resolve_frozen_unpaid_redirect' => [2, 5],
            'withdrawals.resolve_frozen_unpaid_cancel' => [2, 5],
            'withdrawals.resolve_post_payout_exception' => [2, 5],
        ];
        self::assertSame([], (new ActivationReadiness($tenant, true, true, true, true, $holders))->outstanding());
        unset($holders['withdrawals.resolve_frozen_paid']);
        $holders['withdrawals.resolve_frozen_unpaid_redirect'] = [5, 5];
        $holders['withdrawals.resolve_frozen_unpaid_cancel'] = [5, -1, '12', true];
        self::assertSame([
            'withdrawals.resolve_frozen_paid', 'withdrawals.resolve_frozen_unpaid_redirect', 'withdrawals.resolve_frozen_unpaid_cancel',
        ], (new ActivationReadiness($tenant, true, true, true, true, $holders))->outstanding());
        self::assertCount(7, (new ActivationReadiness($tenant, false, false, false, false, $holders))->outstanding());
    }

    public function test_offboarding_requires_verified_zero_undispositioned_items_including_pending_reversals(): void
    {
        $tenant = TenantId::fromInt(7);
        self::assertSame([], (new OffboardingReadiness($tenant, 0, 0, 0, true, true))->outstanding());
        self::assertSame(['pending_reversals'], (new OffboardingReadiness($tenant, 0, 1, 0, true, true))->outstanding());
        self::assertSame(['nonterminal_transactions', 'pending_reversals', 'float_residuals', 'exports_delivered', 'retention_plan'],
            (new OffboardingReadiness($tenant, null, null, null, false, false))->outstanding());
    }
}
