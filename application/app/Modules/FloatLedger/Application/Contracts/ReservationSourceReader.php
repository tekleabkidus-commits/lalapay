<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface ReservationSourceReader
{
    /** @return list<int|string> Bounded identifiers with an assignment or manual hold obligation on the given account. */
    public function requiredSourceIds(Connection $primary, TenantId $tenant, int $agentId, int $limit): array;

    /** Read the source and its assigned agent on the supplied tenant-bound primary snapshot. */
    public function read(Connection $primary, TenantId $tenant, int $sourceId): ?ReservationSource;
}
