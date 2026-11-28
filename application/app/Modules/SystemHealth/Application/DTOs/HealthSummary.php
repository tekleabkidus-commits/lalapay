<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Application\DTOs;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Http\ResponseData;

final readonly class HealthSummary implements ResponseData
{
    public function __construct(public string $status, public string $observedAt, public CorrelationId $correlationId) {}

    /** @return array<string, string> */
    public function toResponseData(): array
    {
        return ['status' => $this->status, 'observed_at' => $this->observedAt, 'correlation_id' => $this->correlationId->value];
    }
}
