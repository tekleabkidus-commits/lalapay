<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

enum AccountIntegrityStatus
{
    case Verified;
    case MissingAccount;
    case Unavailable;
    case Incomplete;
    case Inconsistent;
}
