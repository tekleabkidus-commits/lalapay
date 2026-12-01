<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use Illuminate\Database\Connection;

interface HistoricalCapWindowVerifier
{
    public function verifiesCapWindow(
        Connection $primary,
        TenantId $tenant,
        string $day,
        int $historyId,
        DateTimeImmutable $from,
        DateTimeImmutable $to,
        DateTimeImmutable $eventAt,
    ): bool;
}
