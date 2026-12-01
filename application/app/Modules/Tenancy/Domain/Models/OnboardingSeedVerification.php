<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Models;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;

final readonly class OnboardingSeedVerification
{
    /** @param array<string, mixed> $observations Indexed by OnboardingSeedGroup name. */
    public function __construct(private TenantId $tenant, private array $observations) {}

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
}
