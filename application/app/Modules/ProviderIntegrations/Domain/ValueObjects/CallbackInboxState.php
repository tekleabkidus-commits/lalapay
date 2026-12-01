<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

/** Stored transport/processing evidence for one callback. No case proves an owned financial effect. */
enum CallbackInboxState
{
    case NoMatchingRow;
    case InvalidSignatureRecorded;
    case ContentConflict;
    case AwaitingProcessing;
    case ProcessingRecorded;
    case Superseded;
}
