<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use Illuminate\Database\ConnectionInterface;

final readonly class ProofAuditWriter
{
    public function __construct(private ConnectionInterface $db, private ProbeRepository $records) {}

    public function record(ProbeRecord $record): void
    {
        $this->records->assertOwned($record);
        if (!$this->db->insert("INSERT INTO public.audit_events (tenant_id, actor_type, actor_id, action, entity_type, entity_id, after_value, correlation_id) VALUES (?, 'SYSTEM', NULL, 'e0.probe.recorded', 'E0_PROBE', ?, ?::jsonb, ?)",
            [$record->tenantId->value, $record->id, json_encode(['probe_ref' => $record->probeRef], JSON_THROW_ON_ERROR), $record->correlationId->value])) {
            throw new \RuntimeException('Proof audit insert did not succeed.');
        }
    }
}
