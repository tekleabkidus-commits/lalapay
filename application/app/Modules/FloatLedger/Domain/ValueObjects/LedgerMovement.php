<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Arithmetic columns of one immutable ledger entry used for replay (database/03 §4). */
final readonly class LedgerMovement
{
    public function __construct(
        public FloatAccountKey $account,
        public int $sequence,
        public LedgerEntryType $type,
        public Money $amount,
        public Money $balanceAfter,
    ) {
        $type->assertValidAmount($amount);
        if (!$amount->currency()->isEnabled() || $amount->currency() !== $balanceAfter->currency()
            || $sequence < 1 || $balanceAfter->toMinor() < 0) {
            throw new DomainException('Invalid ledger currency, sequence or ending balance.');
        }
    }

    public function assertFollows(?self $previous): void
    {
        if ($previous === null) {
            if ($this->sequence !== 1 || !$this->balanceAfter->equals($this->amount)) {
                throw new DomainException('Invalid opening ledger movement.');
            }
            return;
        }

        if (!$this->account->equals($previous->account) || $this->sequence - 1 !== $previous->sequence) {
            throw new DomainException('Ledger movement does not follow the expected account and sequence.');
        }

        if (!$previous->balanceAfter->add($this->amount)->equals($this->balanceAfter)) {
            throw new DomainException('Ledger balance does not reconcile.');
        }
    }
}
