<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

enum RoutedDebitEvidence
{
    case ActiveHold;
    case ReleasedHold;
    case ConvertedDebit;
    case Inconsistent;
}
