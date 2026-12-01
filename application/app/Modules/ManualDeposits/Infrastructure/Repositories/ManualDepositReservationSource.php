<?php

declare(strict_types=1);

namespace App\Modules\ManualDeposits\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\ReservationSource;
use App\Modules\FloatLedger\Application\Contracts\ReservationSourceReader;
use Illuminate\Database\Connection;

final readonly class ManualDepositReservationSource implements ReservationSourceReader
{
    public function __construct(private TenantContext $context) {}

    public function requiredSourceIds(Connection $primary, TenantId $tenant, int $agentId, int $limit): array
    {
        $this->context->assertBinding($tenant);
        if ($limit < 1) {
            throw new \InvalidArgumentException('A positive inventory bound is required.');
        }
        $rows = $primary->select(<<<'SQL'
            SELECT id FROM public.manual_deposits
            WHERE tenant_id = ? AND agent_id = ? AND (status <> 'DRAFT' OR status IS NULL)
            ORDER BY id LIMIT ?
            SQL, [$tenant->value, $agentId, $limit], false);
        $this->context->assertBinding($tenant);
        return array_column($rows, 'id');
    }

    public function read(Connection $primary, TenantId $tenant, int $sourceId): ?ReservationSource
    {
        $this->context->assertBinding($tenant);
        $row = $primary->selectOne(<<<'SQL'
            SELECT agent_id, reference, status, amount, currency FROM public.manual_deposits
            WHERE tenant_id = ? AND id = ?
            SQL, [$tenant->value, $sourceId], false);
        $this->context->assertBinding($tenant);
        if ($row === null) {
            return null;
        }

        $amount = Money::fromWire(['amount' => $row->amount, 'currency' => $row->currency]);
        return new ReservationSource($tenant, 'MANUAL_DEPOSIT', $sourceId, $row->agent_id,
            $row->reference, $row->status, $amount, $row->status === 'CONFIRMED' ? $amount : null);
    }
}
