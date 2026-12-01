<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Rules;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\ActivationStaffCoverage;

/** Review of one tenant at one observation. Identity/Authorization supply current eligible holder IDs. */
final readonly class ActivationReadiness
{
    /** @param array<string, list<mixed>> $activeMfaHoldersByPermission */
    public function __construct(
        public TenantId $tenant,
        private bool $seedsVerified,
        private bool $hasCertifiedIntegration,
        private bool $hasBoundaryGrantedAdmin,
        private bool $hasActiveEmergencyActivator,
        private array $activeMfaHoldersByPermission,
    ) {}

    public static function withObservedStaff(
        TenantId $tenant, bool $seedsVerified, bool $hasCertifiedIntegration, bool $hasBoundaryGrantedAdmin,
        ?ActivationStaffCoverage $coverage,
    ): self {
        $matching = $coverage?->tenant === $tenant ? $coverage : null;
        return new self($tenant, $seedsVerified, $hasCertifiedIntegration, $hasBoundaryGrantedAdmin,
            $matching->hasEmergencyActivator ?? false, $matching->activeMfaHolders ?? []);
    }

    /** @return list<string> Outstanding owner checks. Missing evidence never satisfies a requirement. */
    public function outstanding(): array
    {
        $checks = [
            'seed_verification' => $this->seedsVerified,
            'certified_integration' => $this->hasCertifiedIntegration,
            'boundary_granted_admin' => $this->hasBoundaryGrantedAdmin,
            'emergency.activate' => $this->hasActiveEmergencyActivator,
        ];
        foreach (ActivationStaffCoverage::CORE_DUAL as $permission) {
            $distinct = [];
            foreach ($this->activeMfaHoldersByPermission[$permission] ?? [] as $holder) {
                if (is_int($holder) && $holder > 0) {
                    $distinct[$holder] = true;
                }
            }
            $checks[$permission] = count($distinct) >= 2;
        }

        return array_keys(array_filter($checks, static fn (bool $ready): bool => !$ready));
    }
}
