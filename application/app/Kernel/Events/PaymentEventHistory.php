<?php

declare(strict_types=1);

namespace App\Kernel\Events;

use App\Kernel\Clock\StoredInstant;
use Closure;
use DateTimeImmutable;
use stdClass;

/** Reconcile an append-only resource timeline in event-ID order (database/02 §§5.14,10.2). */
final readonly class PaymentEventHistory
{
    /** @param list<stdClass> $events */
    public function __construct(private array $events, private int $maximum) {}

    /**
     * @param array<string,list<string>> $successors
     * @param Closure(stdClass,DateTimeImmutable):bool $checkEvent
     */
    public function compare(string $current, array $successors, Closure $checkEvent): TimelineObservation
    {
        if ($this->events === [] || count($this->events) > $this->maximum) {
            return TimelineObservation::Incomplete;
        }
        $previous = null;
        $lastId = 0;
        foreach ($this->events as $event) {
            $id = filter_var($event->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
            $at = StoredInstant::tryParse($event->occurred_at);
            if ($id === false || $id <= $lastId || $at === null || !is_string($event->to_status)
                || !is_string($event->cause) || trim($event->cause) === '' || $event->from_status !== $previous) {
                return TimelineObservation::Inconsistent;
            }
            $allowed = $previous === null ? ['CREATED'] : ($successors[$previous] ?? []);
            if (!in_array($event->to_status, $allowed, true) || !$checkEvent($event, $at)) {
                return TimelineObservation::Inconsistent;
            }
            $previous = $event->to_status;
            $lastId = $id;
        }

        return $previous === $current ? TimelineObservation::Consistent : TimelineObservation::Inconsistent;
    }
}
