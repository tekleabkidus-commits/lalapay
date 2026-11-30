<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Tenancy\TenantId;

/** Detached identifiers for a record that may be formatted after its execution ends. */
final readonly class LogAttribution
{
    public ?string $correlationId;
    public ?int $tenantId;

    public function __construct(?CorrelationId $correlation, ?TenantId $tenant)
    {
        $this->correlationId = $correlation?->value;
        $this->tenantId = $tenant?->value;
    }
}
