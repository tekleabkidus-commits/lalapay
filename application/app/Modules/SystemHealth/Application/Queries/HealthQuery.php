<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Application\Queries;

use App\Kernel\Correlation\CorrelationId;

final readonly class HealthQuery
{
    public function __construct(public CorrelationId $correlationId) {}
}
