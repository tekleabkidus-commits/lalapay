<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Domain\ValueObjects;

enum ProviderClaimState
{
    case NoMatchingRow;
    case Expired;
    case InFlight;
    case PayloadMismatch;
    case ResponseStatusRecorded;
}
