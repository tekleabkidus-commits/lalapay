<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

/** Result of a bounded comparison of one committed account projection with its ledger. */
enum LedgerReplayStatus
{
    case MissingAccount;
    case Empty;
    /** Every arithmetic row matches this account's currency, signed amount, sequence, and running/final balance. */
    case Verified;
    /** More ledger rows exist than the caller's inspection budget. */
    case Incomplete;
    case Inconsistent;
}
