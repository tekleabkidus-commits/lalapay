<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Application\Contracts;

/** Reconciled observations. Agent attestation records what was declared; it does not prove a bank transfer was never sent. */
enum WithdrawalDisposition
{
    case Unavailable;
    case HeldAwaitingAssignment;
    case ConfirmedCredit;
    case CancelledWithAgentAttestation;
    case CancelledBeforeProcessing;
    case PayoutClaimRecorded;
    case ConfirmationRecovery;
    case RestorationPending;
    case ExceptionReview;
    case LapsedExceptionUnpaidRecorded;
    case ExceptionRestorationPending;
    case ExceptionRestorationFailure;
    case LiveExceptionUnpaidAfterRelease;
}
