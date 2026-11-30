<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Models;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use DateTimeZone;
use InvalidArgumentException;

/** Stored day membership. Its label, zone and bounds belong to the version that generated it. */
final readonly class HistoricalDayWindow
{
    public function __construct(
        public TenantId $tenant,
        public int $settingsHistoryId,
        public string $day,
        public DateTimeZone $timezone,
        public DateTimeImmutable $from,
        public DateTimeImmutable $to,
    ) {
        $label = DateTimeImmutable::createFromFormat('!Y-m-d', $day, new DateTimeZone('UTC'));
        if (!$label || $label->format('Y-m-d') !== $day || $settingsHistoryId < 1 || $from >= $to
            || $from->setTimezone($timezone)->format('Y-m-d') !== $day
            || $to->setTimezone(new DateTimeZone('UTC'))->modify('-1 microsecond')->setTimezone($timezone)->format('Y-m-d') !== $day) {
            throw new InvalidArgumentException('Invalid historical day window.');
        }
    }

    /**
     * Validate the entire ordered observation before returning membership in [from, to).
     * @param list<self> $windows
     */
    public static function covering(TenantId $tenant, array $windows, DateTimeImmutable $at): ?self
    {
        $previous = null;
        $match = null;
        foreach ($windows as $window) {
            if ($window->tenant->value !== $tenant->value) {
                throw new InvalidArgumentException('Day window belongs to another tenant.');
            }
            if ($previous !== null && ($window->from != $previous->to || $window->day <= $previous->day)) {
                throw new InvalidArgumentException('Day windows require contiguous bounds and increasing local dates.');
            }
            if ($at >= $window->from && $at < $window->to) {
                $match = $window;
            }
            $previous = $window;
        }

        return $match;
    }
}
