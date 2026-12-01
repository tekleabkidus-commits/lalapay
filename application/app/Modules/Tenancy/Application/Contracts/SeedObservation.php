<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

/** Only an owner check of persisted state can establish absence or completeness. */
enum SeedObservation
{
    case Verified;
    case Absent;
    case Failed;
    case Unverified;
    case Unavailable;
    case Incomplete;
    case Malformed;
    case Inconsistent;
    case Advanced; // A later valid reporting checkpoint must never be bootstrapped again.
}
