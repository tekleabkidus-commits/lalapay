<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

enum PlayerDailyCountKey: string
{
    case UnpaidDepositCreation = 'player_unpaid_deposits_per_day';
    case AcceptedWithdrawalCancel = 'player_withdrawal_cancels_per_day';

    public function originKind(): string
    {
        return match ($this) {
            self::UnpaidDepositCreation => 'DEPOSIT_REQUEST',
            self::AcceptedWithdrawalCancel => 'WITHDRAWAL_REQUEST',
        };
    }
}
