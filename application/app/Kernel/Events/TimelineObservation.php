<?php

declare(strict_types=1);

namespace App\Kernel\Events;

/** Result of comparing the recorded status sequence, scoped request and supporting metadata. */
enum TimelineObservation
{
    case MissingRequest;
    case Incomplete;
    case Inconsistent;
    case Consistent;
}
