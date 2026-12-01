<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;

interface HistoricalTimezone
{
    public function forVersionAt(Connection $primary, TenantId $tenant, int $historyId, DateTimeImmutable $at): ?DateTimeZone;
}
