<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use Illuminate\Database\Connection;

interface WithdrawalCreditReader
{
    public function inspect(
        Connection $db, TenantId $tenant, string $reference, int $agentId, int $successJournalId, Money $amount, DateTimeImmutable $finalizedAt,
        ?int $expectedFailedJournalId = null,
    ): WithdrawalCreditEvidence;
}
