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
}
