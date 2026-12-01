<?php

declare(strict_types=1);

namespace App\Kernel\Financial;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Events\OutboxObservation;
use App\Kernel\Events\OutboxPublication;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

final readonly class TenantOutboxReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function observe(TenantId $owner, string $eventId): ?OutboxObservation
    {
        if (preg_match('/\A[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\z/i', $eventId) !== 1) {
            throw new InvalidArgumentException('Expected an outbox event UUID.');
        }
        $eventId = strtolower($eventId);
        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($owner, $eventId) {
            if ($owner !== $tenant) {
                throw new InvalidArgumentException('Outbox observation requires its current tenant binding.');
            }
            $rows = $db->select(<<<'SQL'
                SELECT event_id, event_type, schema_version, resource_type, resource_id, resource_version,
                       status, attempt_count, available_at, published_at, created_at
                FROM public.outbox_messages WHERE tenant_id = ? AND event_id = ? LIMIT 2
                SQL, [$tenant->value, $eventId], false);
            if ($rows === []) {
                return null;
            }
            $row = $rows[0];
            $status = is_string($row->status) ? OutboxPublication::tryFrom($row->status) : null;
            if (count($rows) !== 1 || $row->event_id !== $eventId || $status === null
                || !is_string($row->event_type) || trim($row->event_type) === ''
                || !is_string($row->resource_type) || trim($row->resource_type) === ''
                || ($status === OutboxPublication::Published) !== ($row->published_at !== null)) {
                throw new UnexpectedValueException('Invalid outbox event metadata.');
            }
            $created = StoredInstant::parse($row->created_at);
            $published = $row->published_at === null ? null : StoredInstant::parse($row->published_at);
            if ($published !== null && $published < $created) {
                throw new UnexpectedValueException('Outbox publication predates event.');
            }
            return new OutboxObservation($owner, $eventId, $row->event_type, self::integer($row->schema_version, 1),
                $row->resource_type, self::integer($row->resource_id, 1),
                $row->resource_version === null ? null : self::integer($row->resource_version, 0),
                $status, self::integer($row->attempt_count, 0), StoredInstant::parse($row->available_at), $published);
        });
    }

    private static function integer(mixed $value, int $minimum): int
    {
        if ((!is_int($value) && (!is_string($value) || (string) (int) $value !== $value)) || (int) $value < $minimum) {
            throw new UnexpectedValueException('Invalid outbox integer metadata.');
        }
        return (int) $value;
    }
}
