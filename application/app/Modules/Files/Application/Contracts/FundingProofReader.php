<?php

declare(strict_types=1);

namespace App\Modules\Files\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use Illuminate\Database\Connection;

interface FundingProofReader
{
    public function observe(
        Connection $db, TenantId $tenant, int $requestId, string $key, string $digest,
        DateTimeImmutable $submittedAt, DateTimeImmutable $asOf,
    ): ?FundingProofObservation;
}
