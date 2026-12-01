<?php

declare(strict_types=1);

namespace App\Modules\Files\Domain\ValueObjects;

use DomainException;

/** Offline lifecycle of one immutable version, retaining the receipt even after object expiry. */
final readonly class ProofLifecycle
{
    private function __construct(public SealedEvidenceVersion $receipt, public string $status) {}

    public static function completed(SealedEvidenceVersion $receipt): self
    {
        return new self($receipt, 'UPLOADED');
    }

    public function scanned(SealedEvidenceVersion $scanned, ProofScanResult $result): self
    {
        if (!$this->receipt->matches($scanned)) {
            throw new DomainException('Scan refers to a different sealed object version.');
        }
        if ($this->status === 'EXPIRED' || $result === ProofScanResult::ScannerUnavailable) {
            return $this;
        }
        $status = $result === ProofScanResult::Passed ? 'AVAILABLE' : 'QUARANTINED';
        if ($status === $this->status || $this->status === 'QUARANTINED') {
            return $this;
        }
        return new self($this->receipt, $status);
    }

    /** The lifecycle owner supplies the exact version whose retention expiry was observed. */
    public function expired(SealedEvidenceVersion $expired): self
    {
        if (!$this->receipt->matches($expired)) {
            throw new DomainException('Retention expiry refers to a different sealed version.');
        }
        return $this->status === 'EXPIRED' ? $this : new self($this->receipt, 'EXPIRED');
    }

    public function availableFor(SealedEvidenceVersion $expected): bool
    {
        return $this->status === 'AVAILABLE' && $this->receipt->matches($expected);
    }
}
