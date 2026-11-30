<?php

declare(strict_types=1);

namespace App\Modules\Identity\Domain\ValueObjects;

/** Evidence from the visibility projection. No outcome establishes a live session. */
enum SessionRevocationState
{
    case Recorded;
    case NoRecordedRevocation;
    case Missing;
    case ForeignBinding;
    case Unavailable;
}
