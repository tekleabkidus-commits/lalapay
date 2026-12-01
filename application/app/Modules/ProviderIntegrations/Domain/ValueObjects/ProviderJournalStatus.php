<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

/** Physical provider_operations.status (database/02 §5.9), distinct from a normalized adapter result. */
enum ProviderJournalStatus: string
{
    case Pending = 'PENDING';
    case InFlight = 'IN_FLIGHT';
    case Success = 'SUCCESS';
    case Failed = 'FAILED';
    case Ambiguous = 'AMBIGUOUS';
}
