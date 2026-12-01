<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use Illuminate\Database\Connection;

interface FundingPostingReader
{
    public function agrees(
        Connection $db, TenantId $tenant, int $agentId, string $reference, string $kind, Money $amount,
        ?int $ledgerId, ?int $decider, ?DateTimeImmutable $executedAt,
    ): bool;
}
