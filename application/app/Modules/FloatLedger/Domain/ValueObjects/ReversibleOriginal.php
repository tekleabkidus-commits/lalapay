<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Original with no existing reversal path in the observed snapshot. Flows 21–22. */
final readonly class ReversibleOriginal
{
    public function __construct(
        public FloatAccountKey $account,
        public int $entryId,
        public LedgerEntryType $type,
        public Money $signedOriginalAmount,
    ) {
        $type->assertValidAmount($signedOriginalAmount);
        if ($entryId < 1 || !$signedOriginalAmount->currency()->isEnabled()
            || in_array($type, [LedgerEntryType::Reversal, LedgerEntryType::TransferIn, LedgerEntryType::TransferOut], true)) {
            throw new DomainException('Entry is ineligible for a generic reversal.');
        }
    }

    /** Null means an unfunded full debit would require Flow 22. Approval and locking belong to the writer. */
    public function directBalanceAfter(AccountFloatSnapshot $current): ?AccountFloatSnapshot
    {
        if (!$current->account->equals($this->account)) {
            throw new DomainException('The balance and original must belong to the same account.');
        }
        if ($this->signedOriginalAmount->isPositive()
            && $current->balance->available->compareTo($this->signedOriginalAmount) < 0) {
            return null;
        }

        return $current->projectedBalance($this->signedOriginalAmount->negate());
    }
}
