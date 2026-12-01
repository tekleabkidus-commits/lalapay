<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\ActivationStaffCoverage;
use App\Modules\Authorization\Domain\ValueObjects\TenantPermissionCeiling;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermissions;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\Authorization\Application\Contracts\FundingReviewerAccess;
use Closure;
use Illuminate\Database\Connection;
use Illuminate\Database\Query\JoinClause;

/** An offline observation, with identity and tenant ceiling supplied by their owners on the same primary snapshot. */
final readonly class CurrentTenantStaffPermissions implements FundingReviewerAccess
{
    /**
     * @param Closure(Connection, TenantId, int): ?bool $readActiveMfaEnrollment NULL for an absent/inactive tenant user.
     * @param (Closure(Connection, TenantId): ?TenantPermissionCeiling)|null $readTenantCeiling
     */
    public function __construct(
        private Connection $connection,
        private TenantContext $context,
        private Closure $readActiveMfaEnrollment,
        private ?Closure $readTenantCeiling = null,
    ) {}

    /** @return array<int, TenantStaffPermissions> Indexed by observed active tenant user ID. */
    public function observe(string $callerRealm, int ...$userIds): array
    {
        $this->context->current();
        if ($callerRealm !== 'TENANT' || $userIds === [] || min($userIds) < 1) {
            return [];
        }
        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            fn (Connection $primary, TenantId $tenant): array => $this->readActors($primary, $tenant, $userIds)
        );
    }

    /**
     * Compare one current permission before invoking a subject owner in the same primary snapshot.
     * @template T
     * @param Closure(Connection, TenantId): T $readSubject
     * @return T|null
     */
    public function readPermitted(
        TenantId $binding, string $realm, int $actorId, TenantStaffPermission $permission, Closure $readSubject,
    ): mixed {
        $this->context->assertBinding($binding);
        if ($realm !== 'TENANT' || $actorId < 1 || $permission->dangerousClass()) {
            return null;
        }
        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            function (Connection $primary, TenantId $tenant) use ($actorId, $permission, $readSubject): mixed {
                $actor = $this->readActors($primary, $tenant, [$actorId])[$actorId] ?? null;
                return $actor?->holds($tenant, $actorId, $permission) === true ? $readSubject($primary, $tenant) : null;
            }
        );
    }

    public function forFundingReviewer(TenantId $binding, string $realm, int $actorId, Closure $read): mixed
    {
        return $this->readPermitted($binding, $realm, $actorId, TenantStaffPermission::FundingRequestReview, $read);
    }

    /**
     * Missing tenant-specific ceiling evidence cannot establish either a covered or an empty grant set.
     * @param Closure(Connection, TenantId, int): array<array-key, mixed> $readEnrollments Identity owner, complete under the supplied budget.
     */
    public function activationCoverage(Closure $readEnrollments, int $maximumUsers): ?ActivationStaffCoverage
    {
        if ($maximumUsers < 1 || $maximumUsers === PHP_INT_MAX) {
            throw new \InvalidArgumentException('Invalid activation coverage read budget.');
        }
        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            function (Connection $primary, TenantId $tenant) use ($readEnrollments, $maximumUsers): ?ActivationStaffCoverage {
                $ceiling = $this->readTenantCeiling === null ? null : ($this->readTenantCeiling)($primary, $tenant);
                $this->context->assertBinding($tenant);
                if (!$ceiling?->belongsTo($tenant)) {
                    return null;
                }
                $enrollments = $readEnrollments($primary, $tenant, $maximumUsers);
                $this->context->assertBinding($tenant);
                if (count($enrollments) > $maximumUsers) {
                    throw new \LengthException('Active staff owner exceeded the observation budget.');
                }
                $emergency = false;
                $holders = array_fill_keys(ActivationStaffCoverage::CORE_DUAL, []);
                foreach ($enrollments as $userId => $enrolled) {
                    if (!is_int($userId) || $userId < 1 || !is_bool($enrolled)) {
                        throw new \UnexpectedValueException('Invalid active staff owner observation.');
                    }
                    $facts = $this->readGrants($tenant, $userId, $enrolled, $ceiling);
                    $emergency = $emergency || $facts->holds($tenant, $userId, TenantStaffPermission::EmergencyActivate);
                    if ($enrolled) {
                        foreach (ActivationStaffCoverage::CORE_DUAL as $key) {
                            if ($facts->holds($tenant, $userId, TenantStaffPermission::from($key))) {
                                $holders[$key][] = $userId;
                            }
                        }
                    }
                }
                return new ActivationStaffCoverage($tenant, $emergency, $holders);
            }
        );
    }

    /** @param Closure(Connection, TenantId, array<int, TenantStaffPermissions>): bool $compare */
    public function compareActors(string $callerRealm, int $makerId, int $checkerId, Closure $compare): bool
    {
        $this->context->current();
        if ($callerRealm !== 'TENANT' || min($makerId, $checkerId) < 1 || $makerId === $checkerId) {
            return false;
        }
        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            function (Connection $primary, TenantId $tenant) use ($makerId, $checkerId, $compare): bool {
                $actors = $this->readActors($primary, $tenant, [$makerId, $checkerId]);
                return isset($actors[$makerId], $actors[$checkerId]) && $compare($primary, $tenant, $actors);
            }
        );
    }

    /**
     * @param array<array-key, int> $userIds
     * @return array<int, TenantStaffPermissions>
     */
    private function readActors(Connection $primary, TenantId $tenant, array $userIds): array
    {
        $ceiling = $this->readTenantCeiling === null ? null : ($this->readTenantCeiling)($primary, $tenant);
        $this->context->assertBinding($tenant);
        $observations = [];
        foreach (array_unique($userIds) as $userId) {
            $enrolled = ($this->readActiveMfaEnrollment)($primary, $tenant, $userId);
            $this->context->assertBinding($tenant);
            if ($enrolled !== null) {
                $observations[$userId] = $this->readGrants($tenant, $userId, $enrolled, $ceiling);
            }
        }
        return $observations;
    }

    private function readGrants(TenantId $tenant, int $userId, bool $enrolled, ?TenantPermissionCeiling $ceiling): TenantStaffPermissions
    {
        $roles = $allows = $denies = $boundary = [];
        $keys = [];
        foreach (TenantStaffPermission::cases() as $permission) {
            if ($ceiling?->includes($tenant, $permission)) {
                $keys[] = $permission->value;
            }
        }
        if ($keys !== []) {
            $roleGrant = $this->connection->table('public.user_roles as ur')
                ->join('public.roles as r', 'r.id', '=', 'ur.role_id')
                ->join('public.role_permissions as rp', 'rp.role_id', '=', 'r.id')
                ->where('ur.user_realm', 'TENANT')->where('ur.user_id', $userId)
                ->where('r.tenant_id', $tenant->value)->where('r.active', true)->where('r.is_template', false)
                ->whereColumn('rp.permission_id', 'p.id')->selectRaw('1')->limit(1);

            $rows = $this->connection->table('public.permissions as p')
                ->join('public.platform_grant_boundaries as b', 'b.permission_id', '=', 'p.id')
                ->leftJoin('public.user_permission_overrides as o', static function (JoinClause $join) use ($userId): void {
                    $join->on('o.permission_id', '=', 'p.id')->where('o.user_realm', 'TENANT')->where('o.user_id', $userId);
                })
                ->where('p.saas_only', false)->whereIn('p.key', $keys)
                ->select(['p.key', 'o.permission_id as override_permission_id', 'o.effect'])->selectSub($roleGrant, 'role_grant')
                ->useWritePdo()->get();
            $this->context->assertBinding($tenant);
            foreach ($rows as $row) {
                $boundary[] = $row->key;
                if (in_array($row->role_grant, [1, '1'], true)) {
                    $roles[] = $row->key;
                }
                if ($row->effect === 'ALLOW') {
                    $allows[] = $row->key;
                } elseif ($row->override_permission_id !== null) {
                    // Unknown or conflicting override evidence fails closed.
                    $denies[] = $row->key;
                }
            }
        }
        return new TenantStaffPermissions('TENANT', $tenant, $userId, true, $enrolled, [$roles], $allows, $denies, $boundary);
    }
}
