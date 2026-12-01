<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

/** The observed generation-zero checkpoint has PostgreSQL's '-infinity' floor. */
enum ReportCheckpointFloor
{
    case Bootstrap;
}
