<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\Models\OnboardingSeedVerification;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use Closure;
use Illuminate\Database\Connection;

/** Inspect all available owners in one bound read-only snapshot. */
final readonly class TenantSeedVerificationReader
{
    /**
     * @param array<string, Closure(Connection, TenantId): SeedObservation> $ownerChecks Indexed by OnboardingSeedGroup name.
     */
    public function __construct(
        private Connection $connection,
        private TenantContext $context,
        private array $ownerChecks,
    ) {}

    public function inspect(): OnboardingSeedVerification
    {
        $snapshot = new TenantReadSnapshot($this->connection, $this->context);
        return $snapshot->run(function (Connection $connection, TenantId $binding): OnboardingSeedVerification {
            $observations = [];
            foreach (OnboardingSeedGroup::cases() as $group) {
                $check = $this->ownerChecks[$group->name] ?? null;
                if ($check !== null) {
                    $observations[$group->name] = $check($connection, $binding);
                    $this->context->assertBinding($binding);
                }
            }

            return new OnboardingSeedVerification($binding, $observations);
        });
    }
}
