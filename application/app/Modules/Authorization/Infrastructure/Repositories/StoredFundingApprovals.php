<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Application\Contracts\FundingApprovalReader;
use Illuminate\Database\Connection;
use InvalidArgumentException;

final readonly class StoredFundingApprovals implements FundingApprovalReader
{
    public function __construct(private TenantReadSnapshot $snapshot, private string $resourceType, private int $maximumAttempts)
    {
        if (trim($resourceType) === '' || $maximumAttempts < 1 || $maximumAttempts === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected the resource discriminator and a bounded history.');
        }
    }

    public function records(Connection $db, TenantId $tenant, int $requestId, ?int $linkedId): ?array
    {
        $this->snapshot->assertActive($db, $tenant);
        $rows = $db->select(<<<'SQL'
            SELECT id, action_type, resource_type, resource_id, payload_hash, status, initiated_by, approved_by,
                   created_at, decided_at, executed_at
            FROM public.dual_approval_requests WHERE tenant_id = ? AND
              (id = ? OR (action_type = 'FUNDING_REQUEST_APPROVE' AND resource_type = ? AND resource_id = ?))
            ORDER BY id LIMIT ?
            SQL, [$tenant->value, $linkedId, $this->resourceType, $requestId, $this->maximumAttempts + 1], false);
        foreach ($rows as $row) {
            if ($row->action_type !== 'FUNDING_REQUEST_APPROVE' || $row->resource_type !== $this->resourceType
                || (string) $row->resource_id !== (string) $requestId) {
                return null;
            }
        }
        $this->snapshot->assertActive($db, $tenant);
        return count($rows) <= $this->maximumAttempts ? array_values($rows) : null;
    }
}
