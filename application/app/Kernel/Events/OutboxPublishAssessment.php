<?php

declare(strict_types=1);

namespace App\Kernel\Events;

/** Expected publisher handling under backend/05 §3, without dispatching or recording publication. */
enum OutboxPublishAssessment
{
    case StaleObservation;
    case NotDue;
    case PublicationRecordExpected;
    case RetryAfterBackoff;
    case DeadLetterAndAlert;
    case DeliveryUncertain;
}
