<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use App\Kernel\Errors\MissingTenantContextException;
use JsonSerializable;
use LogicException;

/** Container-scoped execution state. Entry owners must derive the ID before binding. */
final class TenantContext implements JsonSerializable
{
    private ?TenantId $tenant = null;

    public function bind(int $tenantId): TenantId
    {
        if ($this->tenant !== null) { throw new LogicException('Tenant context is already bound.'); }
        return $this->tenant = TenantId::fromInt($tenantId);
    }

    public function current(): TenantId
    {
        return $this->tenant ?? throw new MissingTenantContextException();
    }

    public function currentOrNull(): ?TenantId { return $this->tenant; }

    public function assertMatches(TenantId $tenant): void
    {
        if ($this->current()->value !== $tenant->value) { throw new TenantMismatchException(); }
    }

    public function assertBinding(TenantId $owner): void
    {
        $this->assertMatches($owner);
        if ($this->tenant !== $owner) { throw new LogicException('Tenant execution unit has ended.'); }
    }

    public function clear(): void { $this->tenant = null; }

    /**
     * @template T
     * @param callable(TenantId): T $operation
     * @return T
     */
    public function run(int $tenantId, callable $operation): mixed
    {
        $tenant = $this->bind($tenantId);
        try { return $operation($tenant); }
        finally { $this->clear(); }
    }

    public function jsonSerialize(): never { throw new LogicException('Tenant execution context cannot be serialized.'); }
    public function __serialize(): never { throw new LogicException('Tenant execution context cannot be serialized.'); }
    private function __clone() {}
}
