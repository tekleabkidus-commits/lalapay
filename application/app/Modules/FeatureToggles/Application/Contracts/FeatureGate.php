<?php

declare(strict_types=1);

namespace App\Modules\FeatureToggles\Application\Contracts;

/** Effective configuration for entry only. Permissions and emergency controls have separate owners. */
interface FeatureGate
{
    public function tenantEnabled(FeatureKey $key): bool;

    public function agentEnabled(FeatureKey $key, int $agentId): bool;
}
