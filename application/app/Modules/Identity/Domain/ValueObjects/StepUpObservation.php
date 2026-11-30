<?php

declare(strict_types=1);

namespace App\Modules\Identity\Domain\ValueObjects;

use App\Kernel\Clock\Clock;
use DateTimeImmutable;
use InvalidArgumentException;

/** Observed append-only mfa_reauth_events row. Reading evidence never performs a challenge. */
final readonly class StepUpObservation
{
    public function __construct(
        public int $eventId,
        private SessionBinding $binding,
        private string $action,
        private bool $succeeded,
        private DateTimeImmutable $verifiedAt,
    ) {
        if ($eventId < 1 || trim($action) === '') {
            throw new InvalidArgumentException('Invalid step-up event.');
        }
    }

    public function freshFor(
        SessionBinding $expected,
        ?SessionObservation $currentSession,
        string $action,
        int $windowSeconds,
        Clock $clock,
    ): bool {
        $now = $clock->now();
        // Measure elapsed time across UTC offset changes and preserve the exact microsecond cutoff.
        $elapsedSeconds = $now->getTimestamp() - $this->verifiedAt->getTimestamp();
        $insideWindow = $elapsedSeconds < $windowSeconds
            || ($elapsedSeconds === $windowSeconds && $now->format('u') < $this->verifiedAt->format('u'));

        return $windowSeconds > 0
            && $this->succeeded
            && $this->action === $action
            && $this->binding->matches($expected)
            && $currentSession !== null
            && $currentSession->matchesAt($expected, $now)
            && $currentSession->createdAt <= $this->verifiedAt
            && $this->verifiedAt <= $now
            && $insideWindow;
    }
}
