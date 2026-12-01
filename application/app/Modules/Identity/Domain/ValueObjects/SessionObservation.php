<?php

declare(strict_types=1);

namespace App\Modules\Identity\Domain\ValueObjects;

use DateTimeImmutable;

/** Current server-store observation, supplied by the reader for this decision. */
final readonly class SessionObservation
{
    public function __construct(
        public SessionBinding $binding,
        public DateTimeImmutable $createdAt,
        private DateTimeImmutable $lastSeenAt,
        private DateTimeImmutable $absoluteExpiresAt,
        private DateTimeImmutable $idleExpiresAt,
        private ?DateTimeImmutable $revokedAt,
    ) {}

    public function matchesAt(SessionBinding $expected, DateTimeImmutable $now): bool
    {
        return $this->binding->matches($expected)
            && $this->revokedAt === null
            && $this->createdAt <= $this->lastSeenAt
            && $this->lastSeenAt <= $now
            && $now < $this->absoluteExpiresAt
            && $now < $this->idleExpiresAt;
    }
}
