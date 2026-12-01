<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Domain\ValueObjects;

/** Observation of a single routed deposit credit intent. No result grants permission to complete or retry. */
enum RoutedCreditAssessment
{
    case Unavailable;
    case AwaitingProvider;
    case AmbiguousWithActiveHold;
    case FailedWithReleasedHold;
    case MatchedPostedEffect;
    case ConflictingEvidence;
}
