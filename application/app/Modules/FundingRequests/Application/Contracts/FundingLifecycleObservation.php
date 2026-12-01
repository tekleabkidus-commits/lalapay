<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Application\Contracts;

use DateTimeImmutable;

/** A current owner observation. The caller supplies separate actor authorization and public scope. */
final readonly class FundingLifecycleObservation
{
    public function __construct(
        public string $reference,
        public string $kind,
        public string $amount,
        public string $currency,
        public string $status,
        public string $proof,
        public string $approval,
        public bool $posted,
        public ?bool $resubmittable,
        public DateTimeImmutable $createdAt,
        public DateTimeImmutable $updatedAt,
        public DateTimeImmutable $reviewSlaAt,
    ) {}
}
