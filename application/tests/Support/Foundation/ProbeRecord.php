<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Tenancy\TenantId;

/** Internal database projection; repositories/writers revalidate context ownership. */
final readonly class ProbeRecord
{
    public function __construct(public int $id, public TenantId $tenantId, public string $probeRef,
        public CorrelationId $correlationId)
    {
        if ($id < 1) { throw new \InvalidArgumentException('Invalid inserted resource.'); }
    }
}
