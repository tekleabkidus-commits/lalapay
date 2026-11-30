<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

enum LedgerEntryType: string
{
    case DepositDebit = 'DEPOSIT_DEBIT';
    case WithdrawalCredit = 'WITHDRAWAL_CREDIT';
    case ManualDepositDebit = 'MANUAL_DEPOSIT_DEBIT';
    case AdminTopup = 'ADMIN_TOPUP';
    case AdminDeduction = 'ADMIN_DEDUCTION';
    case CommissionCredit = 'COMMISSION_CREDIT';
    case AdjustmentCredit = 'ADJUSTMENT_CREDIT';
    case AdjustmentDebit = 'ADJUSTMENT_DEBIT';
    case Reversal = 'REVERSAL';
    case WithdrawalExceptionCredit = 'WITHDRAWAL_EXCEPTION_CREDIT';
    case TransferOut = 'TRANSFER_OUT';
    case TransferIn = 'TRANSFER_IN';

    public function assertValidAmount(Money $amount): void
    {
        $valid = match ($this) {
            self::DepositDebit, self::ManualDepositDebit, self::AdminDeduction,
            self::AdjustmentDebit, self::TransferOut => $amount->toMinor() < 0,
            self::WithdrawalCredit, self::AdminTopup, self::CommissionCredit,
            self::AdjustmentCredit, self::WithdrawalExceptionCredit, self::TransferIn => $amount->isPositive(),
            self::Reversal => !$amount->isZero(),
        };
        if (!$valid) {
            throw new DomainException('Signed amount conflicts with ledger entry type.');
        }
    }

    /** backend/04 §6 items 4–7. Deposit finality consumes a previously committed hard hold. */
    public function requiresAvailableForPosting(Money $amount): bool
    {
        $this->assertValidAmount($amount);
        return match ($this) {
            self::AdminDeduction, self::AdjustmentDebit, self::TransferOut => true,
            self::Reversal => !$amount->isPositive(),
            default => false,
        };
    }
}
