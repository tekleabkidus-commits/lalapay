<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Four balance components from domains/05 §3. A writer must obtain all inputs under the account lock. */
final readonly class FloatBalance
{
    public Money $available;

    public function __construct(
        public Money $ledgerBalance,
        public Money $activeExposure,
        public Money $activeHolds,
    ) {
        if (!$ledgerBalance->currency()->isEnabled()) {
            throw new DomainException('Float account currency is not enabled.');
        }
        if ($ledgerBalance->toMinor() < 0 || $activeExposure->toMinor() < 0 || $activeHolds->toMinor() < 0) {
            throw new DomainException('Balance and active commitments must be nonnegative.');
        }
        $afterExposure = $ledgerBalance->subtract($activeExposure);
        if ($afterExposure->compareTo($activeHolds) < 0) {
            throw new DomainException('Active commitments exceed the ledger balance.');
        }
        $this->available = $afterExposure->subtract($activeHolds);
    }

    public function canReserve(Money $amount): bool
    {
        if (!$amount->isPositive()) {
            throw new DomainException('A reservation requires a positive amount.');
        }
        return $this->available->compareTo($amount) >= 0;
    }
}
