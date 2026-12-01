<?php

declare(strict_types=1);

namespace App\Modules\Reporting\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\HistoricalCapWindowVerifier;
use App\Modules\Tenancy\Application\Contracts\HistoricalTimezone;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Observe a bounded tenant calendar on the caller's primary snapshot; never generate or repair its boundaries. */
final readonly class StoredDayWindowReader implements HistoricalCapWindowVerifier
{
    public function __construct(private TenantContext $context, private HistoricalTimezone $history, private int $windowBudget)
    {
        if ($windowBudget < 1 || $windowBudget === PHP_INT_MAX) {
            throw new InvalidArgumentException('Invalid day window observation budget.');
        }
    }

    public function verifiesCapWindow(
        Connection $primary, TenantId $tenant, string $day, int $historyId,
        DateTimeImmutable $from, DateTimeImmutable $to, DateTimeImmutable $eventAt,
    ): bool {
        $this->context->assertBinding($tenant);
        if (!$primary->getPdo()->inTransaction() || $primary->transactionLevel() !== 1) {
            throw new \LogicException('Calendar membership requires the owner snapshot.');
        }
        if ($eventAt < $from || $eventAt >= $to || $historyId < 1) {
            return false;
        }
        $rows = $primary->table('public.statement_day_windows')->where('tenant_id', $tenant->value)->orderBy('day')
            ->limit($this->windowBudget + 1)->useWritePdo()->get(['day','timezone','settings_history_id','window_from','window_to']);
        if ($rows->count() > $this->windowBudget) {
            throw new UnexpectedValueException('Stored calendar exceeds its observation budget.');
        }
        $eventZone = $this->history->forVersionAt($primary, $tenant, $historyId, $eventAt);
        $matches = false;
        $previousTo = $previousDay = $previousZone = null;
        $previousEndsAtMidnight = true;
        $utc = new DateTimeZone('UTC');
        foreach ($rows as $row) {
            $start = StoredInstant::tryParse($row->window_from);
            $end = StoredInstant::tryParse($row->window_to);
            $version = filter_var($row->settings_history_id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]);
            if ($start === null || $end === null || $start >= $end || $version === false || !is_string($row->day)) {
                return false;
            }
            $zone = $this->history->forVersionAt($primary, $tenant, $version, $start);
            if ($zone === null || $zone->getName() !== $row->timezone
                || $start->setTimezone($zone)->format('Y-m-d') !== $row->day
                || $end->setTimezone($utc)->modify('-1 microsecond')->setTimezone($zone)->format('Y-m-d') !== $row->day) {
                return false;
            }
            $midnight = new DateTimeImmutable($row->day, $zone);
            $startsAtMidnight = $start == $midnight;
            $changedZone = $previousZone !== null && $previousZone !== $row->timezone;
            if (($previousTo !== null && ($start != $previousTo || $row->day <= $previousDay))
                || ((!$startsAtMidnight || !$previousEndsAtMidnight) && !$changedZone)) {
                return false;
            }
            if ($row->day === $day && $start == $from && $end == $to && $eventZone?->getName() === $row->timezone) {
                $matches = true;
            }
            $previousTo = $end;
            $previousDay = $row->day;
            $previousZone = $row->timezone;
            $previousEndsAtMidnight = $end == $midnight->modify('+1 day')->setTime(0, 0);
        }
        $this->context->assertBinding($tenant);

        return $matches && $previousEndsAtMidnight;
    }
}
