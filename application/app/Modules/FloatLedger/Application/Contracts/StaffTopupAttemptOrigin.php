<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

/** Attempt history independently established before inspecting visible ledger rows. */
enum StaffTopupAttemptOrigin
{
    case NotSubmitted;
    case ConfirmedRetryableRollback;
    case ConfirmedOtherRollback;
    case Unresolved;
}
