<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use Illuminate\Database\ConnectionInterface;

final readonly class ProofOutboxWriter
{
    public function __construct(private ConnectionInterface $db, private ProbeRepository $records) {}

    public function record(ProbeRecord $record, string $eventId): void
    {
        $this->records->assertOwned($record);
        if (!$this->db->insert("INSERT INTO public.outbox_messages (tenant_id, event_id, event_type, schema_version, resource_type, resource_id, resource_version, payload) VALUES (?, ?::uuid, 'e0.probe.recorded', 1, 'E0_PROBE', ?, 1, ?::jsonb)",
            [$record->tenantId->value, $eventId, $record->id, json_encode(['probe_ref' => $record->probeRef,
                'correlation_id' => $record->correlationId->value], JSON_THROW_ON_ERROR)])) {
            throw new \RuntimeException('Proof outbox insert did not succeed.');
        }
    }
}
