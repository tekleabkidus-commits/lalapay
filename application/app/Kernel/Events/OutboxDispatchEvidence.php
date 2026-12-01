<?php

declare(strict_types=1);

namespace App\Kernel\Events;

/** What the publisher knows about dispatch of the complete fan-out for a single event. */
enum OutboxDispatchEvidence
{
    case AllDispatched;
    case DispatchFailed;
    case OutcomeUnknown;
}
