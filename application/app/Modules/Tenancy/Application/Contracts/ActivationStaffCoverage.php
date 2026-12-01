<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;

/** Current holder evidence for the security/13 §6 core activation requirements. */
final readonly class ActivationStaffCoverage
{
    public const CORE_DUAL = [
        'deposits.resolve_on_behalf_confirm',
        'withdrawals.resolve_frozen_paid',
        'withdrawals.resolve_frozen_unpaid_redirect',
        'withdrawals.resolve_frozen_unpaid_cancel',
        'withdrawals.resolve_post_payout_exception',
    ];

    /** @param array<string, list<int>> $activeMfaHolders */
    public function __construct(public TenantId $tenant, public bool $hasEmergencyActivator, public array $activeMfaHolders) {}
}
