<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Models;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use DateTimeZone;

/** Projection for consumers binding expiry, action SLA and reassignment limits at their own documented instants. */
final readonly class BoundTransactionSettings
{
    public function __construct(
        public TenantId $tenant,
        public int $historyId,
        public int $version,
        public DateTimeZone $timezone,
        public DateTimeImmutable $effectiveFrom,
        public ?DateTimeImmutable $effectiveTo,
        public DateTimeImmutable $boundAt,
        public int $depositExpirySeconds,
        public int $agentActionSlaSeconds,
        public int $maxReassignments,
    ) {}
}
