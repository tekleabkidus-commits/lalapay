<?php

declare(strict_types=1);

namespace App\Modules\Files\Domain\ValueObjects;

/** Scanned availability is one prerequisite. Entity authorization and audited access belong to the read service. */
final readonly class EvidenceScanObservation
{
    public function __construct(
        private SealedEvidenceVersion $stored,
        private string $fileStatus,
        private string $scanStatus,
        private ?SealedEvidenceVersion $scanned,
    ) {}

    public function matchesAvailableVersion(SealedEvidenceVersion $expected): bool
    {
        return $this->fileStatus === 'AVAILABLE'
            && $this->scanStatus === 'PASSED'
            && $this->stored->matches($expected)
            && $this->scanned !== null
            && $this->scanned->matches($expected);
    }
}
