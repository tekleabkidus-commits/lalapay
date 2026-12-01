<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum CallbackAckSemantics: string
{
    case FinancialFinality = 'FINANCIAL_FINALITY';
    case ReceivedOnly = 'RECEIVED_ONLY';
}
