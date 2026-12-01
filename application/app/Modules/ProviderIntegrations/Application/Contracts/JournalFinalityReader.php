<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface JournalFinalityReader
{
    /** Inspect an exact operation within the caller's primary tenant snapshot. */
    public function finality(Connection $db, TenantId $tenant, int $journalId, JournalIntent $expected, ?string $resourceFinalityRef): ?JournalFinality;
}
