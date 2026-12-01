<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

interface UsedWithdrawalReasons
{
    public function matchesCancellation(Connection $db, TenantId $tenant, int $withdrawalId, int $version,
        string $actor, int $actorId, bool $fromProcessing, ?string $revokedCause): bool;

    /** Compare the reason in force when this assignment acted, including the explicit unpaid attestation. */
    public function matches(Connection $db, TenantId $tenant, int $withdrawalId, int $version, string $action,
        string $actor, bool $requireUnpaid, int $eventActorId): bool;
}
