<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Prepares arithmetic columns for the one ledger append. No database or source links are written. */
final class LedgerAppend
{
    /** Caller supplies the last ledger movement and account projection from the same locked attempt. */
    public static function next(
        FloatAccountKey $account,
        FloatBalance $balance,
        ?LedgerMovement $previous,
        LedgerEntryType $type,
        Money $signedAmount,
        ?Money $matchedActiveHold = null,
    ): LedgerMovement {
        $type->assertValidAmount($signedAmount);
        if ($previous === null ? !$balance->ledgerBalance->isZero()
            : !$account->equals($previous->account) || !$balance->ledgerBalance->equals($previous->balanceAfter)
                || $previous->sequence === PHP_INT_MAX) {
            throw new DomainException('Ledger head and locked account balance must agree.');
        }

        $requiresHold = $type === LedgerEntryType::DepositDebit || $type === LedgerEntryType::ManualDepositDebit;
        if ($requiresHold !== ($matchedActiveHold !== null)) {
            throw new DomainException('Exactly the held finality debits require an active hold.');
        }
        if ($type->requiresAvailableForPosting($signedAmount) && !$balance->canReserve($signedAmount->negate())) {
            throw new DomainException('Debit exceeds AVAILABLE.');
        }

        $entry = new LedgerMovement(
            $account,
            ($previous->sequence ?? 0) + 1,
            $type,
            $signedAmount,
            $balance->ledgerBalance->add($signedAmount),
        );
        if ($matchedActiveHold !== null) {
            HoldResolution::convert($account, $balance, $matchedActiveHold, $entry);
        }

        return $entry;
    }
}
