<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

/** The two mutually exclusive withdrawal credit effects (backend/04 §29A). */
enum WithdrawalCreditEvidence
{
    case Normal;
    case ExceptionWithoutPriorJournal;
    case ExceptionWithPriorJournal;
    case ExceptionWithMatchedPriorJournal;
    case Inconsistent;
}
