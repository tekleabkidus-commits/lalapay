<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Projection arithmetic for one matched ACTIVE hold already included in the locked totals. */
final class HoldResolution
{
    public static function release(FloatBalance $balance, Money $hold): FloatBalance
    {
        return new FloatBalance(
            $balance->ledgerBalance,
            $balance->activeExposure,
            self::remainingHolds($balance, $hold),
        );
    }

    /** Provider finality must supply the matching immutable source link in the same transaction. */
    public static function convert(FloatAccountKey $account, FloatBalance $balance, Money $hold, LedgerMovement $debit): FloatBalance
    {
        if (!$account->equals($debit->account)
            || !in_array($debit->type, [LedgerEntryType::DepositDebit, LedgerEntryType::ManualDepositDebit], true)
            || !$debit->amount->equals($hold->negate())
            || !$balance->ledgerBalance->subtract($hold)->equals($debit->balanceAfter)) {
            throw new DomainException('Hold conversion requires its account and exact finality debit.');
        }

        return new FloatBalance(
            $debit->balanceAfter,
            $balance->activeExposure,
            self::remainingHolds($balance, $hold),
        );
    }

    private static function remainingHolds(FloatBalance $balance, Money $hold): Money
    {
        if (!$hold->isPositive() || $balance->activeHolds->compareTo($hold) < 0) {
            throw new DomainException('Hold must be positive and included in the active hold total.');
        }

        return $balance->activeHolds->subtract($hold);
    }
}
