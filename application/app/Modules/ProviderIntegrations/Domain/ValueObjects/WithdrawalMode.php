<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum WithdrawalMode: string
{
    case ReserveConfirmRelease = 'RESERVE_CONFIRM_RELEASE';
    case DebitAndRefund = 'DEBIT_AND_REFUND';
    case PspCallback = 'PSP_CALLBACK';
}
