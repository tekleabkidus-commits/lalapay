<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

/**
 * Evidence available after a pure database attempt (backend/04 §4 and §30.3).
 * A durable outcome must match tenant, permanent intent identity and canonical payload.
 */
enum FinancialCommitEvidence
{
    case MatchingDurableOutcome;
    case ConflictingDurableOutcome;
    case RetryableDatabaseRollback;
    case OtherConfirmedRollback;
    case Unknown;
}
