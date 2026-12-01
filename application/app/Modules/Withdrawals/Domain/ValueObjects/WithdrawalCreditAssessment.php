<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Domain\ValueObjects;

enum WithdrawalCreditAssessment
{
    case Unavailable;
    case ConflictingEvidence;
    case NormalCreditMatched;
    case LateSuccessWithLapsedExceptionCredit;
    case PriorFailureUnverified;
    case LateSuccessWithLinkedFailedConfirmation;
}
