<?php

declare(strict_types=1);

namespace App\Modules\Identity\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LengthException;
use UnexpectedValueException;

/** Read only the active tenant user's enrollment flag from the current primary snapshot. */
final readonly class CurrentTenantStaff
{
    public function __construct(private TenantContext $context) {}

    /** @return array<int, bool> ACTIVE tenant users with their current MFA enrollment. */
    public function enrollments(Connection $primary, TenantId $tenant, int $maximumUsers): array
    {
        $this->context->assertBinding($tenant);
        if ($maximumUsers < 1 || $maximumUsers === PHP_INT_MAX) {
            throw new InvalidArgumentException('Invalid active user read budget.');
        }
        $rows = $primary->select(<<<'SQL'
            SELECT id, CASE WHEN mfa_enrolled = TRUE THEN 1 WHEN mfa_enrolled = FALSE THEN 0 END AS enrolled
            FROM public.tenant_users WHERE tenant_id = ? AND status = 'ACTIVE' ORDER BY id LIMIT ?
            SQL, [$tenant->value, $maximumUsers + 1], false);
        $this->context->assertBinding($tenant);
        if (count($rows) > $maximumUsers) {
            throw new LengthException('Incomplete active tenant staff inventory.');
        }
        $enrollments = [];
        foreach ($rows as $row) {
            $id = filter_var($row->id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]);
            if ($id === false || (string) $id !== (string) $row->id || array_key_exists($id, $enrollments)) {
                throw new UnexpectedValueException('Invalid active staff identity.');
            }
            $enrollments[$id] = match ($row->enrolled) {
                1, '1' => true, 0, '0' => false, default => throw new UnexpectedValueException('Invalid staff MFA enrollment.'),
            };
        }
        return $enrollments;
    }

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
