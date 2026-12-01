<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;

/** Offline arithmetic for movements that leave routing exposures and hard holds intact. */
final readonly class AccountFloatSnapshot
{
    public function __construct(public FloatAccountKey $account, public FloatBalance $balance) {}

    public function projectedBalance(Money $signedAmount): self
    {
        return new self($this->account, new FloatBalance(
            $this->balance->ledgerBalance->add($signedAmount),
            $this->balance->activeExposure,
            $this->balance->activeHolds,
        ));
    }
}
