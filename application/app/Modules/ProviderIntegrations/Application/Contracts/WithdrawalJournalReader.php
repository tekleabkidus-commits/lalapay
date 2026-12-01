<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use DateTimeImmutable;

interface WithdrawalJournalReader
{
    public function initialHoldMatches(Connection $db, TenantId $tenant, int $journalId, JournalIntent $intent,
        string $reference, string $holdReference, DateTimeImmutable $createdAt, DateTimeImmutable $pendingAt, DateTimeImmutable $heldAt): bool;

    public function withdrawalPath(Connection $db, TenantId $tenant, int $journalId, JournalIntent $intent,
        string $reference, string $holdReference, ?string $finalityReference, ?int $priorId = null, ?JournalIntent $priorIntent = null): ?WithdrawalJournalPath;
}
