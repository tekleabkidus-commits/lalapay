<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;

/** Read-only effective day boundary supplied by the historical settings owner. */
interface HistoricalDay
{
    public function tenantId(): TenantId;

    public function startsAt(): DateTimeImmutable;

    public function endsAt(): DateTimeImmutable;

    public function sameWindow(self $other): bool;
}
