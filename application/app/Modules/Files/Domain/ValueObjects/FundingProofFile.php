<?php

declare(strict_types=1);

namespace App\Modules\Files\Domain\ValueObjects;

use DateTimeImmutable;

/** Facts from the Files owner's persisted row and exact-version scan receipt. No client upload fields. */
final readonly class FundingProofFile
{
    public function __construct(
        public ProofStorageVersion $object, public int $size, public string $digest, public DateTimeImmutable $completedAt,
        public string $status, public string $scanStatus, public ?SealedEvidenceVersion $scanned,
        public ?DateTimeImmutable $scannedAt, public ?DateTimeImmutable $expiredAt,
    ) {}
}
