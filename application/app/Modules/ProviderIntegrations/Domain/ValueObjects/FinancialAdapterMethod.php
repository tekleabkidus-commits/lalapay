<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

/** Financial ProviderAdapter methods in domains/19 §3. */
enum FinancialAdapterMethod: string
{
    case Credit = 'creditPlayer';
    case Hold = 'holdWithdrawal';
    case Confirm = 'confirmWithdrawal';
    case Release = 'releaseWithdrawal';
    case Refund = 'refundWithdrawal';
}
