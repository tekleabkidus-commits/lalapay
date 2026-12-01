<?php

declare(strict_types=1);

namespace App\Modules\Agents\Domain\ValueObjects;

/** A lifecycle condition for the owning flow. No value grants permission to execute. */
enum LifecycleDisposition
{
    case Ineligible;
    case NoPriorBinding;
    case SubjectToFlowGuards;
    case ExistingWorkOnly;
    case PaymentWindowRunsWithoutAgent;
    case StaffResolveOnBehalf;
    case RedirectBySystem;
    case FreezeForReview;
    case SystemCompletes;
    case SystemCompletesWithRecoveryEvaluation;
    case FinanceDiscretion;
    case CollectionOrCorrection;
    case CreditRequiresRecoveryEvaluation;
    case ApprovedFrozenRecipientPolicyAndRecovery;
    case CorrectionGuards;
    case OnboardingOnly;
    case ReadAndPermittedCompletions;
}
