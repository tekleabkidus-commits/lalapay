<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;

/** Read-only claim inventory, not a lock, permission or proof of rollback. */
final readonly class StaffTopupLedgerObservation
{
    private function __construct(
        public StaffOperationReference $reference,
        public bool $claimVisible,
        public ?StaffTopupLedgerReceipt $receipt,
    ) {}

    public static function noVisibleClaim(StaffOperationReference $reference): self
    {
        return new self($reference, false, null);
    }

    public static function unverifiedClaim(StaffOperationReference $reference): self
    {
        return new self($reference, true, null);
    }

    public static function withReceipt(StaffTopupLedgerReceipt $receipt): self
    {
        return new self($receipt->reference, true, $receipt);
    }
}
