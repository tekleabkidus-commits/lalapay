<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Application\Contracts\TransferApprovalReader;
use Illuminate\Database\Connection;

final readonly class DatabaseTransferApprovalReader implements TransferApprovalReader
{
    public function __construct(private TenantContext $context) {}

    public function approvals(Connection $connection, TenantId $tenant, int $limit): array
    {
        $this->context->assertBinding($tenant);
        if ($limit < 1) {
            throw new \InvalidArgumentException('Observation limit must be positive.');
        }
        $rows = $connection->select(<<<'SQL'
            SELECT id, resource_id, resource_type, payload_hash, initiated_by, approved_by, status, created_at, decided_at, executed_at
            FROM public.dual_approval_requests
            WHERE tenant_id = ? AND action_type = 'TRANSFER_CORRECTION'
            ORDER BY id LIMIT ?
            SQL, [$tenant->value, $limit], false);
        $this->context->assertBinding($tenant);
        return $rows;
    }
}
