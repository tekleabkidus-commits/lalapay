<?php

declare(strict_types=1);

namespace App\Kernel\Events;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

/** A scoped reconciliation input consumed only on the request owner’s existing read-only snapshot. */
interface PaymentEventReader
{
    public function read(Connection $primary, TenantId $tenant, string $resource, int $id, int $maximum): PaymentEventHistory;
}
