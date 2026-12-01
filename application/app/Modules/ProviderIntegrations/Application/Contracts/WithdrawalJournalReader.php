<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface WithdrawalJournalReader
{
    public function withdrawalPath(Connection $db, TenantId $tenant, int $journalId, JournalIntent $intent,
        string $reference, string $holdReference, ?string $finalityReference, ?int $priorId = null, ?JournalIntent $priorIntent = null): ?WithdrawalJournalPath;
}
