<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use Illuminate\Database\ConnectionInterface;

final readonly class ProbeRepository
{
    public function __construct(private ConnectionInterface $db, private TenantContext $context) {}

    public function insert(RecordFoundationProof $command): ProbeRecord
    {
        $tenant = $this->context->current();
        $row = $this->db->selectOne('INSERT INTO e0_test.probe_records (tenant_id, probe_ref, correlation_id) VALUES (?, ?::uuid, ?) RETURNING id, tenant_id, probe_ref, correlation_id',
            [$tenant->value, $command->probeRef, $command->correlationId->value], false);
        if (!is_object($row) || !isset($row->id, $row->tenant_id, $row->probe_ref, $row->correlation_id)
            || (string) $row->tenant_id !== (string) $tenant->value || $row->probe_ref !== $command->probeRef
            || $row->correlation_id !== $command->correlationId->value
            || filter_var($row->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false) {
            throw new TenantMismatchException();
        }
        return new ProbeRecord((int) $row->id, $tenant, $row->probe_ref, $command->correlationId);
    }

    public function assertOwned(ProbeRecord $record): void
    {
        $this->context->assertMatches($record->tenantId);
        $row = $this->db->selectOne('SELECT correlation_id FROM e0_test.probe_records WHERE tenant_id = ? AND id = ? AND probe_ref = ?::uuid',
            [$this->context->current()->value, $record->id, $record->probeRef], false);
        if (!is_object($row) || ($row->correlation_id ?? null) !== $record->correlationId->value) {
            throw new TenantMismatchException();
        }
    }
}
