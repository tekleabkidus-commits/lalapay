<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Tenancy\TenantContext;
use Illuminate\Database\Connection;
use PDO;
use UnexpectedValueException;

/** Read back the immutable facts on a separately qualified observer connection. */
final readonly class FoundationProofObserver
{
    public function __construct(private Connection $db, private TenantContext $context) {}

    public function confirm(RecordFoundationProof $command): ProofResult
    {
        $owner = $this->context->current();
        $pdo = $this->db->getPdo();
        if ($this->db->transactionLevel() !== 0 || $pdo->inTransaction()) {
            throw new \LogicException('Confirmation requires a fresh observation outside a transaction.');
        }

        // One statement observes one snapshot. Include conflicting events for this
        // resource as well as an event ID attached to another resource in this tenant.
        // Use that exact handle so a read replica or reconnect cannot replace it.
        $statement = $pdo->prepare(<<<'SQL'
            SELECT p.id, p.correlation_id, a.actor_type, a.actor_id, a.action, a.after_value,
                   a.correlation_id AS audit_correlation, o.event_id, o.event_type,
                   o.schema_version, o.resource_type, o.resource_id, o.resource_version, o.payload
            FROM e0_test.probe_records AS p
            JOIN public.audit_events AS a
              ON a.tenant_id = p.tenant_id AND a.entity_type = 'E0_PROBE' AND a.entity_id = p.id
            JOIN public.outbox_messages AS o
              ON o.tenant_id = p.tenant_id AND
                 (o.event_id = ? OR (o.resource_type = 'E0_PROBE' AND o.resource_id = p.id))
            WHERE p.tenant_id = ? AND p.probe_ref = ?
            LIMIT 2
            SQL);
        if ($statement === false || !$statement->execute([$command->eventId, $owner->value, $command->probeRef])) {
            throw new \RuntimeException('Foundation observer database read failed.');
        }
        $rows = $statement->fetchAll(PDO::FETCH_OBJ);
        if ($statement->errorCode() !== '00000') {
            throw new \RuntimeException('Foundation observer result could not be read.');
        }
        $this->context->assertBinding($owner);

        $row = $rows[0] ?? null;
        $id = ReturnedIdentity::parse($row->id ?? null);
        $correlation = $command->correlationId->value;
        if (count($rows) !== 1 || $id === null || $row->correlation_id !== $correlation
            || $row->actor_type !== 'SYSTEM' || $row->actor_id !== null || $row->action !== 'e0.probe.recorded'
            || $row->audit_correlation !== $correlation
            || $row->event_id !== $command->eventId || $row->event_type !== 'e0.probe.recorded'
            || $row->resource_type !== 'E0_PROBE' || ReturnedIdentity::parse($row->resource_id) !== $id
            || ReturnedIdentity::parse($row->schema_version) !== 1 || ReturnedIdentity::parse($row->resource_version) !== 1
            || !self::matchesPayload($row->after_value, ['probe_ref' => $command->probeRef])
            || !self::matchesPayload($row->payload, ['correlation_id' => $correlation, 'probe_ref' => $command->probeRef])) {
            throw new UnexpectedValueException('Foundation proof could not be confirmed. Investigate before any retry.');
        }

        return new ProofResult(new ProbeRecord($id, $owner, $command->probeRef, $command->correlationId), $command->eventId);
    }

    /** @param array<string,string> $expected */
    private static function matchesPayload(mixed $value, array $expected): bool
    {
        $payload = is_string($value) ? json_decode($value, true) : null;
        if (!is_array($payload)) {
            return false;
        }
        ksort($payload);
        return $payload === $expected;
    }
}
