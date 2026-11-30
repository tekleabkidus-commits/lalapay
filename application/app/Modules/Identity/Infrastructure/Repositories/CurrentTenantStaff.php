<?php

declare(strict_types=1);

namespace App\Modules\Identity\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

/** Read only the active tenant user's enrollment flag from the current primary snapshot. */
final readonly class CurrentTenantStaff
{
    public function __construct(private TenantContext $context) {}

    public function activeMfaEnrollment(Connection $connection, TenantId $binding, int $userId): ?bool
    {
        $this->context->assertBinding($binding);
        $row = $connection->selectOne(<<<'SQL'
            SELECT CASE WHEN mfa_enrolled = TRUE THEN 1 WHEN mfa_enrolled = FALSE THEN 0 END AS enrolled
            FROM public.tenant_users
            WHERE tenant_id = ? AND id = ? AND status = 'ACTIVE'
            SQL, [$binding->value, $userId], false);
        $this->context->assertBinding($binding);
        return match ($row?->enrolled) {
            1, '1' => true,
            0, '0' => false,
            default => null,
        };
    }
}
