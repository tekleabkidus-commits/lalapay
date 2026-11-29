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
        $this->context->assertBinding($tenant);
        $id = ReturnedIdentity::parse($row->id ?? null);
        if ($id === null || ReturnedIdentity::parse($row->tenant_id ?? null) !== $tenant->value
            || ($row->probe_ref ?? null) !== $command->probeRef
            || ($row->correlation_id ?? null) !== $command->correlationId->value) {
            throw new TenantMismatchException();
        }
        return new ProbeRecord($id, $tenant, $command->probeRef, $command->correlationId);
    }

    public function assertOwned(ProbeRecord $record): void
    {
        $owner = $this->context->current();
        $this->context->assertMatches($record->tenantId);
        $row = $this->db->selectOne('SELECT correlation_id FROM e0_test.probe_records WHERE tenant_id = ? AND id = ? AND probe_ref = ?::uuid',
            [$owner->value, $record->id, $record->probeRef], false);
        $this->context->assertBinding($owner);
        if (!is_object($row) || ($row->correlation_id ?? null) !== $record->correlationId->value) {
            throw new TenantMismatchException();
        }
    }
}
