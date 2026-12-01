<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use Illuminate\Database\Connection;

interface RoutedDebitReader
{
    public function inspect(Connection $db, TenantId $tenant, int $depositId, string $reference, int $agentId, int $journalId, Money $amount, ?DateTimeImmutable $finalizedAt): RoutedDebitEvidence;
}
