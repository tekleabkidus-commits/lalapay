<?php

declare(strict_types=1);

namespace App\Modules\AgentPaymentAccounts\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;

/** Metadata observed at the read snapshot; excludes holder, display, vault and identifier data. */
final readonly class PaymentAccountVersion
{
    public function __construct(
        public TenantId $tenant,
        public int $agentId,
        public int $methodId,
        public int $accountId,
        public int $versionId,
        public int $versionNumber,
    ) {}
}
