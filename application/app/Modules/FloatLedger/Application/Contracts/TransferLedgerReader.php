<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface TransferLedgerReader
{
    /** Read at most $limit candidate entries, including malformed transfer links, on the caller's snapshot.
     * @return array<array-key, \stdClass>
     */
    public function entries(Connection $connection, TenantId $tenant, int $limit): array;
    /**
     * @param list<int> $ids Declared account identities for one bounded group of transfers.
     * @return array<array-key, \stdClass>
     */
    public function accounts(Connection $connection, TenantId $tenant, array $ids): array;
}
