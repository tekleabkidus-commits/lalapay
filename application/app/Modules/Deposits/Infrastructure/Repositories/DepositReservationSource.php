<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\ReservationSource;
use App\Modules\FloatLedger\Application\Contracts\ReservationSourceReader;
use Illuminate\Database\Connection;

final readonly class DepositReservationSource implements ReservationSourceReader
{
    public function __construct(private TenantContext $context) {}

    public function requiredSourceIds(Connection $primary, TenantId $tenant, int $agentId, int $limit): array
    {
        $this->context->assertBinding($tenant);
        if ($limit < 1) {
            throw new \InvalidArgumentException('A positive inventory bound is required.');
        }
        $rows = $primary->select(<<<'SQL'
            SELECT deposit_id AS id FROM public.deposit_assignments
            WHERE tenant_id = ? AND agent_id = ?
            ORDER BY deposit_id LIMIT ?
            SQL, [$tenant->value, $agentId, $limit], false);
        $this->context->assertBinding($tenant);
        return array_column($rows, 'id');
    }

    public function read(Connection $primary, TenantId $tenant, int $sourceId): ?ReservationSource
    {
        $this->context->assertBinding($tenant);
        $rows = $primary->select(<<<'SQL'
            SELECT d.reference, d.status, d.currency, d.requested_amount, d.confirmed_amount, a.agent_id
            FROM public.deposit_requests d JOIN public.deposit_assignments a
              ON a.tenant_id = d.tenant_id AND a.deposit_id = d.id
            WHERE d.tenant_id = ? AND d.id = ? LIMIT 2
            SQL, [$tenant->value, $sourceId], false);
        $this->context->assertBinding($tenant);
        if (count($rows) !== 1) {
            return null;
        }

        $row = $rows[0];
        return new ReservationSource(
            $tenant, 'DEPOSIT', $sourceId, $row->agent_id, $row->reference, $row->status,
            Money::fromWire(['amount' => $row->requested_amount, 'currency' => $row->currency]),
            $row->confirmed_amount === null ? null : Money::fromWire(['amount' => $row->confirmed_amount, 'currency' => $row->currency]),
        );
    }
}
