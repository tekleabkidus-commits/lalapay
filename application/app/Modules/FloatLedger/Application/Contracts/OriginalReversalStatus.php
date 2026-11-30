<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

enum OriginalReversalStatus
{
    case MissingOriginal;
    case IneligibleOriginal;
    case NoReversal;
    case Direct;
    case Outstanding;
    case Posted;
    case WrittenOff;
    case Inconsistent;
}
