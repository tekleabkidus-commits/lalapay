<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\Models\OnboardingSeedVerification;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use Closure;
use Illuminate\Database\QueryException;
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
        private ?TenantSeedIntent $original = null,
        private bool $requireExistingTenant = false,
    ) {}

    public function inspect(): OnboardingSeedVerification
    {
        $snapshot = new TenantReadSnapshot($this->connection, $this->context);
        return $snapshot->run(function (Connection $connection, TenantId $binding): OnboardingSeedVerification {
            $observations = [];
            if ($this->requireExistingTenant) {
                try {
                    $tenantRows = $connection->transaction(static fn () => $connection->select(
                        'SELECT id FROM public.tenants WHERE id = ? LIMIT 2', [$binding->value], false,
                    ));
                } catch (QueryException) {
                    $tenantRows = [];
                }
                $this->context->assertBinding($binding);
                if (count($tenantRows) !== 1 || ($this->original !== null && !$this->original->belongsTo($binding))) {
                    foreach (OnboardingSeedGroup::cases() as $group) {
                        $observations[$group->name] = SeedObservation::Unavailable;
                    }
                    return new OnboardingSeedVerification($binding, $observations);
                }
            }
            foreach (OnboardingSeedGroup::cases() as $group) {
                $check = $this->ownerChecks[$group->name] ?? null;
                if ($check !== null) {
                    try {
                        // A missing dependency table must not abort all subsequent PostgreSQL reads.
                        $observations[$group->name] = $connection->transaction(static fn () => $check($connection, $binding));
                    } catch (QueryException) {
                        $observations[$group->name] = SeedObservation::Unavailable;
                    }
                    $this->context->assertBinding($binding);
                }
            }

            return new OnboardingSeedVerification($binding, $observations, $this->original);
        });
    }
}
