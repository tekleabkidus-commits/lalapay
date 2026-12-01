<?php

declare(strict_types=1);

namespace App\Kernel\Financial;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Events\OutboxCandidatePage;
use App\Kernel\Events\OutboxObservation;
use App\Kernel\Events\OutboxPublication;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use DateTimeImmutable;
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
            if (count($rows) !== 1 || $rows[0]->event_id !== $eventId) {
                throw new UnexpectedValueException('Ambiguous outbox identity.');
            }
            return self::observation($owner, $rows[0]);
        });
    }

    /** Inspect at most the configured budget in row-ID order. An empty page can have a continuation. */
    public function duePage(TenantId $owner, int $afterId, int $budget, DateTimeImmutable $asOf): OutboxCandidatePage
    {
        if ($afterId < 0 || $budget < 1 || $budget === PHP_INT_MAX) {
            throw new InvalidArgumentException('Invalid outbox scan cursor or budget.');
        }
        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($owner, $afterId, $budget, $asOf) {
            if ($tenant !== $owner) {
                throw new InvalidArgumentException('Outbox candidate scan requires its current tenant binding.');
            }
            $rows = $db->select(<<<'SQL'
                SELECT id, event_id, event_type, schema_version, resource_type, resource_id, resource_version,
                       status, attempt_count, available_at, published_at, created_at
                FROM public.outbox_messages WHERE tenant_id = ? AND id > ? AND status IN ('PENDING','FAILED')
                ORDER BY id LIMIT ?
                SQL, [$owner->value, $afterId, $budget + 1], false);
            $due = [];
            foreach ($rows as $index => $row) {
                $id = self::integer($row->id, 1);
                if ($id <= $afterId) {
                    throw new UnexpectedValueException('Ambiguous outbox cursor.');
                }
                if ($index === $budget) {
                    return new OutboxCandidatePage($due, $afterId);
                }
                $event = self::observation($owner, $row);
                if ($event->dueForPublication($asOf)) {
                    $due[] = $event;
                }
                $afterId = $id;
            }
            return new OutboxCandidatePage($due, null);
        });
    }

    private static function observation(TenantId $owner, \stdClass $row): OutboxObservation
    {
        $status = is_string($row->status) ? OutboxPublication::tryFrom($row->status) : null;
        if (!is_string($row->event_id) || preg_match('/\A[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\z/', $row->event_id) !== 1
            || $status === null
            || !is_string($row->event_type) || trim($row->event_type) === ''
            || !is_string($row->resource_type) || trim($row->resource_type) === ''
            || ($status === OutboxPublication::Published) !== ($row->published_at !== null)) {
            throw new UnexpectedValueException('Invalid outbox event metadata.');
        }
        $created = StoredInstant::parse($row->created_at);
        $available = StoredInstant::parse($row->available_at);
        if ($available < $created) {
            throw new UnexpectedValueException('Outbox availability predates event creation.');
        }
        $published = $row->published_at === null ? null : StoredInstant::parse($row->published_at);
        if ($published !== null && $published < $created) {
            throw new UnexpectedValueException('Outbox publication predates event.');
        }
        return new OutboxObservation($owner, $row->event_id, $row->event_type, self::integer($row->schema_version, 1),
            $row->resource_type, self::integer($row->resource_id, 1),
            $row->resource_version === null ? null : self::integer($row->resource_version, 0),
            $status, self::integer($row->attempt_count, 0), $available, $published);
    }

    private static function integer(mixed $value, int $minimum): int
    {
        if ((!is_int($value) && (!is_string($value) || (string) (int) $value !== $value)) || (int) $value < $minimum) {
            throw new UnexpectedValueException('Invalid outbox integer metadata.');
        }
        return (int) $value;
    }
}
