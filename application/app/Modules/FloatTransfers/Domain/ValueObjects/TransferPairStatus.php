<?php

declare(strict_types=1);

namespace App\Modules\FloatTransfers\Domain\ValueObjects;

/** Financial transfer-pair and correction-link observation. Storage failures propagate to the caller. */
enum TransferPairStatus
{
    case Empty;
    case Verified;
    case Inconsistent;
    case Incomplete;
}
