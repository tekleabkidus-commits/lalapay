<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

/** Offline decisions for Phase A/C receipt handling. Never a decision to repeat a provider call. */
enum FinancialCommitDisposition
{
    case ReturnRecordedOutcome;
    case RefuseConflictingIntent;
    case RetryFromAdmission;
    case ReturnRollbackFailure;
    case ResolveOnPrimary;

    public static function fromEvidence(FinancialCommitEvidence $evidence): self
    {
        return match ($evidence) {
            FinancialCommitEvidence::MatchingDurableOutcome => self::ReturnRecordedOutcome,
            FinancialCommitEvidence::ConflictingDurableOutcome => self::RefuseConflictingIntent,
            FinancialCommitEvidence::RetryableDatabaseRollback => self::RetryFromAdmission,
            FinancialCommitEvidence::OtherConfirmedRollback => self::ReturnRollbackFailure,
            FinancialCommitEvidence::Unknown => self::ResolveOnPrimary,
        };
    }
}
