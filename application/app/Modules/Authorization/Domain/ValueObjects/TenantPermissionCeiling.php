<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;

/** Per-tenant ceiling from a qualified owner observation for this binding. */
final readonly class TenantPermissionCeiling
{
    /** @param list<string> $keys */
    public function __construct(private TenantId $binding, private array $keys) {}

    public function belongsTo(TenantId $binding): bool
    {
        return $this->binding === $binding;
    }

    public function includes(TenantId $binding, TenantStaffPermission $permission): bool
    {
        return $this->includesKey($binding, $permission->value);
    }

    public function includesKey(TenantId $binding, string $key): bool
    {
        return $this->binding === $binding && in_array($key, $this->keys, true);
    }
}
