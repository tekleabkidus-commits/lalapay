<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

/** Agent daily amount subset of the closed domains/24 §3 catalog. */
enum AgentDailyAmountLimitKey: string
{
    case Deposit = 'deposit_daily_amount';
    case Withdrawal = 'withdrawal_daily_amount';
    case ManualDeposit = 'manual_deposit_daily_amount';
}
