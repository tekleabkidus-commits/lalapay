<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface OriginalReversalReader
{
    public function read(Connection $primary, TenantId $tenant, int $accountId, int $originalId): OriginalReversalEvidence;
}
