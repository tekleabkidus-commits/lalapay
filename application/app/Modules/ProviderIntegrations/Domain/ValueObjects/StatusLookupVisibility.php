<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum StatusLookupVisibility: string
{
    case AcceptedAndCompleted = 'ACCEPTED_AND_COMPLETED';
    case CompletedOnly = 'COMPLETED_ONLY';
}
