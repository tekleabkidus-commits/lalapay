<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

enum RecoveryReceiptStatus
{
    case Missing;
    case Incomplete;
    case Inconsistent;
    case RecordedItemsConsistent;
}
