<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use DateTimeImmutable;
use Illuminate\Database\Connection;

interface WithdrawalDispositionReader
{
    public function inspectOnPrimary(Connection $db, TenantId $tenant, int $withdrawalId, int $playerRefId, Money $amount,
        int $journalId, JournalIntent $intent, DateTimeImmutable $asOf, ?int $checkoutSessionId = null,
        ?int $agentId = null): WithdrawalDisposition;
}
