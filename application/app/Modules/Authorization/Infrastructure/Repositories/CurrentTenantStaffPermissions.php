<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Domain\ValueObjects\TenantPermissionCeiling;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermissions;
use App\Kernel\Financial\TenantReadSnapshot;
use Closure;
use Illuminate\Database\Connection;
use Illuminate\Database\Query\JoinClause;

/** An offline observation, with identity and tenant ceiling supplied by their owners on the same primary snapshot. */
final readonly class CurrentTenantStaffPermissions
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
