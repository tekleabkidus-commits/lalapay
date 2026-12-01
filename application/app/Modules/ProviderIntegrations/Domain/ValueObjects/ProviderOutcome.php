<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum ProviderOutcome: string
{
    case Success = 'SUCCESS';
    case DefinitiveFailure = 'DEFINITIVE_FAILURE';
    case Ambiguous = 'AMBIGUOUS';
}
