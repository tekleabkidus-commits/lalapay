<?php

declare(strict_types=1);

namespace App\Modules\Files\Domain\ValueObjects;

enum ProofScanResult
{
    case Passed;
    case Failed;
    case RequiresRewrite;
    case ScannerUnavailable;
}
