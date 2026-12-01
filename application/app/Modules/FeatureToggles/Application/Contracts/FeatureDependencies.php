<?php

declare(strict_types=1);

namespace App\Modules\FeatureToggles\Application\Contracts;

use App\Kernel\Tenancy\TenantId;

/** Operation-scoped owner facts, including the applicable provider, policy or Files capability. */
interface FeatureDependencies
{
    public function metFor(TenantId $tenant, FeatureKey $key, ?int $agentId): bool;
}
