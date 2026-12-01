<?php

declare(strict_types=1);

namespace App\Modules\Agents\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;

/** Non-PII profile fields for an already scoped observation. */
final readonly class AgentProfileObservation
{
    public function __construct(
        public TenantId $tenant,
        public int $agentId,
        public string $publicReference,
        public AgentStatus $status,
    ) {}
}
