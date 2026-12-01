<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum CallbackProcessingDisposition
{
    case Unmatched;
    case Contradiction;
    case PreviouslyProcessed;
    case AwaitOwnerFinalityReview;
}
