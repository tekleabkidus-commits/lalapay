<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Models;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;

final readonly class OnboardingSeedVerification
{
    /** @param array<string, mixed> $observations Indexed by OnboardingSeedGroup name. */
    public function __construct(private TenantId $tenant, private array $observations, private ?TenantSeedIntent $original = null) {}

    /** @return list<OnboardingSeedGroup> */
    public function groupsWith(SeedObservation $state): array
    {
        $matching = [];
        foreach (OnboardingSeedGroup::cases() as $group) {
            $observation = $this->observations[$group->name] ?? null;
            if (!$observation instanceof SeedObservation) {
                $observation = SeedObservation::Unverified;
            }
            if ($observation === $state) {
                $matching[] = $group;
            }
        }
        return $matching;
    }

    public function verifiedFor(TenantId $binding): bool
    {
        return $this->tenant === $binding
            && count($this->groupsWith(SeedObservation::Verified)) === count(OnboardingSeedGroup::cases());
    }

    /**
     * Groups confirmed absent on the observed snapshot. A provisioner must lock and recheck eligibility and absence
     * before changing anything. Reporting bootstrap additionally requires proof that no financial writer ran.
     * @return list<OnboardingSeedGroup>
     */
    public function missingForRetry(TenantId $binding, TenantSeedIntent $retry): array
    {
        if ($this->tenant !== $binding || !$retry->belongsTo($binding) || !$this->original?->sameRequest($retry)) {
            return [];
        }

        return array_values(array_filter(
            $this->groupsWith(SeedObservation::Absent),
            static fn (OnboardingSeedGroup $group): bool => match ($group) {
                OnboardingSeedGroup::ProtectedWithdrawalReasons => true,
                OnboardingSeedGroup::DefaultReasonTemplates => $retry->methodUnavailableReasonCode !== null && $retry->networkOutageReasonCode !== null,
                OnboardingSeedGroup::SettingsDefaults => $retry->settings !== null,
                OnboardingSeedGroup::MethodAdoption => $retry->methodCodes !== null && $retry->methodCodes !== [],
                OnboardingSeedGroup::BrandingDefaults => $retry->branding !== null,
                OnboardingSeedGroup::GrantBoundary, OnboardingSeedGroup::ReportCheckpoint => false,
            },
        ));
    }
}
