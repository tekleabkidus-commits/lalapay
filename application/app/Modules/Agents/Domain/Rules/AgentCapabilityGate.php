<?php

declare(strict_types=1);

namespace App\Modules\Agents\Domain\Rules;

use App\Modules\Agents\Domain\ValueObjects\AgentCapability as Action;
use App\Modules\Agents\Domain\ValueObjects\AgentStatus as Status;
use App\Modules\Agents\Domain\ValueObjects\LifecycleDisposition as Result;

/** Offline lifecycle contract. Writers must re-read status and all other guards under their own locks. */
final class AgentCapabilityGate
{
    public static function disposition(Status $status, Action $action): Result
    {
        // domains/02 §3 and ERRATA-V4.4 item 21. This is the system override, including during revocation.
        if ($action === Action::StartedProviderOperation) {
            return Result::SystemCompletes;
        }

        return match ($action) {
            Action::NewDepositRouting, Action::NewWithdrawalAssignment, Action::CreateManualDeposit,
            Action::NewExposure, Action::SendParentTransfer, Action::PresenceEligibility,
            Action::SubmitTopUpRequest => $status === Status::Active ? Result::SubjectToFlowGuards : Result::Ineligible,

            Action::AwaitingPaymentDeposit, Action::SubmittedDeposit,
            Action::AssignedWithdrawal, Action::ProcessingWithdrawal => match ($status) {
                Status::Pending => Result::NoPriorBinding,
                Status::Active => Result::SubjectToFlowGuards,
                Status::Suspended => Result::ExistingWorkOnly,
                Status::Blocked, Status::RiskFrozen => match ($action) {
                    Action::AwaitingPaymentDeposit => Result::PaymentWindowRunsWithoutAgent,
                    Action::SubmittedDeposit => Result::StaffResolveOnBehalf,
                    Action::AssignedWithdrawal => Result::RedirectBySystem,
                    Action::ProcessingWithdrawal => Result::FreezeForReview,
                },
            },

            Action::ClaimedWithdrawal => match ($status) {
                Status::Pending => Result::NoPriorBinding,
                Status::RiskFrozen => Result::SystemCompletesWithRecoveryEvaluation,
                default => Result::SystemCompletes,
            },

            Action::SubmitCashOutRequest, Action::ExecuteCashOutRequest => match ($status) {
                Status::Active, Status::Suspended => Result::SubjectToFlowGuards,
                default => Result::Ineligible,
            },
            Action::ExecuteTopUpRequest => match ($status) {
                Status::Active => Result::SubjectToFlowGuards,
                Status::Suspended => Result::FinanceDiscretion,
                default => Result::Ineligible,
            },
            Action::StaffLedgerOperation => match ($status) {
                Status::Blocked => Result::CollectionOrCorrection,
                Status::RiskFrozen => Result::CreditRequiresRecoveryEvaluation,
                default => Result::SubjectToFlowGuards,
            },
            Action::ReceiveParentTransfer => match ($status) {
                Status::Active => Result::SubjectToFlowGuards,
                Status::RiskFrozen => Result::ApprovedFrozenRecipientPolicyAndRecovery,
                default => Result::Ineligible,
            },
            // All statuses require the original, full correction, distinct approval, available funds,
            // zero outstanding source debt and destination credit-first recovery (domains/31 §6).
            Action::CorrectTransfer => Result::CorrectionGuards,
            Action::PortalLogin => match ($status) {
                Status::Pending => Result::OnboardingOnly,
                Status::Active => Result::SubjectToFlowGuards,
                Status::Suspended => Result::ReadAndPermittedCompletions,
                Status::Blocked, Status::RiskFrozen => Result::Ineligible,
            },
        };
    }
}
