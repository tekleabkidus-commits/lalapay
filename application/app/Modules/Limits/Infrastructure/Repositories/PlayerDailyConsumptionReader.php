<?php

declare(strict_types=1);

namespace App\Modules\Limits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Limits\Domain\ValueObjects\PlayerDailyCountKey;
use App\Modules\Tenancy\Application\Contracts\HistoricalCapWindowVerifier;
use DateTimeImmutable;
use Illuminate\Database\Connection;

/** Compare a previously identified accepted origin event to its immutable player count and historical window. */
final readonly class PlayerDailyConsumptionReader
{
    public function __construct(private Connection $db, private TenantContext $context, private HistoricalCapWindowVerifier $calendar) {}

    public function matches(
        TenantId $tenant, int $playerId, PlayerDailyCountKey $key, int $originId, int $originVersion,
        DateTimeImmutable $acceptedAt,
    ): bool {
        $this->context->assertBinding($tenant);
        if (min($playerId, $originId, $originVersion) < 1) {
            return false;
        }
        return (new TenantReadSnapshot($this->db, $this->context))->run(
            function (Connection $primary) use ($tenant, $playerId, $key, $originId, $originVersion, $acceptedAt): bool {
                $rows = $primary->table('public.cap_consumptions')
                    ->where('tenant_id', $tenant->value)->where('subject_realm', 'PLAYER')->where('subject_id', $playerId)
                    ->where('limit_key', $key->value)->where('origin_kind', $key->originKind())->where('origin_id', $originId)
                    ->limit(2)->useWritePdo()->get(['player_ref_id', 'staff_user_id', 'origin_event_version', 'event_at',
                        'settings_history_id', 'window_kind', 'cap_day', 'window_from', 'window_to', 'consumed_count', 'consumed_amount', 'currency']);
                $row = $rows->first();
                if ($rows->count() !== 1 || $row === null || (string) $row->player_ref_id !== (string) $playerId
                    || $row->staff_user_id !== null || (string) $row->origin_event_version !== (string) $originVersion
                    || $row->window_kind !== 'DAILY' || !is_string($row->cap_day) || (string) $row->consumed_count !== '1'
                    || $row->consumed_amount !== null || $row->currency !== null) {
                    return false;
                }
                $historyId = filter_var($row->settings_history_id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]);
                $from = StoredInstant::tryParse($row->window_from);
                $to = StoredInstant::tryParse($row->window_to);
                $eventAt = StoredInstant::tryParse($row->event_at);
                return $historyId !== false && $from !== null && $to !== null && $eventAt !== null && $eventAt == $acceptedAt
                    && $this->calendar->verifiesCapWindow($primary, $tenant, $row->cap_day, $historyId, $from, $to, $eventAt);
            }
        );
    }
}
