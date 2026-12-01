<?php

declare(strict_types=1);

namespace App\Modules\Files\Application\Contracts;

use DateTimeImmutable;

final readonly class FundingProofObservation
{
    public function __construct(
        public string $status, private ?DateTimeImmutable $passedAt,
        public ?DateTimeImmutable $quarantinedAt, private ?DateTimeImmutable $expiredAt,
    ) {}

    public function passedBy(DateTimeImmutable $at): bool
    {
        return $this->passedAt !== null && $this->passedAt <= $at
            && ($this->expiredAt === null || $at < $this->expiredAt);
    }
}
