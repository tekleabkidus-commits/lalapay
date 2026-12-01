<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use DateTimeImmutable;
use InvalidArgumentException;

/** Offline Phase-B lifecycle evidence. A stale observation requires a fresh CAS before recovery. */
final readonly class JournalAttempt
{
    public function __construct(public ProviderJournalStatus $status, public int $count, public ?DateTimeImmutable $lastAttemptAt)
    {
        if ($count < 0 || ($count === 0) !== ($lastAttemptAt === null)
            || ($status === ProviderJournalStatus::Pending) !== ($count === 0)) {
            throw new InvalidArgumentException('Inconsistent provider attempt markers.');
        }
    }

    public function isStaleInFlight(DateTimeImmutable $asOf, int $timeoutSeconds, int $marginSeconds): bool
    {
        if ($timeoutSeconds < 1 || $marginSeconds < 0 || $timeoutSeconds > PHP_INT_MAX - $marginSeconds) {
            throw new InvalidArgumentException('Invalid provider class timeout or margin.');
        }
        if ($this->status !== ProviderJournalStatus::InFlight || $this->lastAttemptAt === null || $asOf <= $this->lastAttemptAt) {
            return false;
        }
        // Compare whole seconds first, retaining the exact microsecond at the strict threshold.
        $elapsed = $asOf->getTimestamp() - $this->lastAttemptAt->getTimestamp();
        $threshold = $timeoutSeconds + $marginSeconds;
        return $elapsed > $threshold || ($elapsed === $threshold && $asOf->format('u') > $this->lastAttemptAt->format('u'));
    }
}
