<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Domain\ValueObjects;

enum ProviderReplayDisposition
{
    case ConflictingIntent;
    case AwaitClaimCompletion;
    case RecoverRecordedResource;
    case TerminalResponseRecorded;
    case MissingPermanentBinding;
    case NeedsClaimAndPermanentGuard;
}
