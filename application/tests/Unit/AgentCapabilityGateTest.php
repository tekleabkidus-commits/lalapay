<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Modules\Agents\Domain\Rules\AgentCapabilityGate;
use App\Modules\Agents\Domain\ValueObjects\AgentCapability as A;
use App\Modules\Agents\Domain\ValueObjects\AgentStatus as S;
use App\Modules\Agents\Domain\ValueObjects\LifecycleDisposition as D;
use PHPUnit\Framework\TestCase;

final class AgentCapabilityGateTest extends TestCase
{
    public function test_owner_matrix_in_status_order_including_both_request_directions(): void
    {
        $subject = D::SubjectToFlowGuards;
        $deny = D::Ineligible;
        $unbound = D::NoPriorBinding;
        $existing = D::ExistingWorkOnly;
        $system = D::SystemCompletes;
        $correction = D::CorrectionGuards;
        $rows = [
            [A::NewDepositRouting, $deny, $subject, $deny, $deny, $deny],
            [A::NewWithdrawalAssignment, $deny, $subject, $deny, $deny, $deny],
            [A::AwaitingPaymentDeposit, $unbound, $subject, $existing, D::PaymentWindowRunsWithoutAgent, D::PaymentWindowRunsWithoutAgent],
            [A::SubmittedDeposit, $unbound, $subject, $existing, D::StaffResolveOnBehalf, D::StaffResolveOnBehalf],
            [A::AssignedWithdrawal, $unbound, $subject, $existing, D::RedirectBySystem, D::RedirectBySystem],
            [A::ProcessingWithdrawal, $unbound, $subject, $existing, D::FreezeForReview, D::FreezeForReview],
            [A::ClaimedWithdrawal, $unbound, $system, $system, $system, D::SystemCompletesWithRecoveryEvaluation],
            [A::CreateManualDeposit, $deny, $subject, $deny, $deny, $deny],
            [A::SubmitTopUpRequest, $deny, $subject, $deny, $deny, $deny],
            [A::SubmitCashOutRequest, $deny, $subject, $subject, $deny, $deny],
            [A::ExecuteTopUpRequest, $deny, $subject, D::FinanceDiscretion, $deny, $deny],
            [A::ExecuteCashOutRequest, $deny, $subject, $subject, $deny, $deny],
            [A::StaffLedgerOperation, $subject, $subject, $subject, D::CollectionOrCorrection, D::CreditRequiresRecoveryEvaluation],
            [A::SendParentTransfer, $deny, $subject, $deny, $deny, $deny],
            [A::ReceiveParentTransfer, $deny, $subject, $deny, $deny, D::ApprovedFrozenRecipientPolicyAndRecovery],
            [A::CorrectTransfer, $correction, $correction, $correction, $correction, $correction],
            [A::PortalLogin, D::OnboardingOnly, $subject, D::ReadAndPermittedCompletions, $deny, $deny],
            [A::PresenceEligibility, $deny, $subject, $deny, $deny, $deny],
            [A::NewExposure, $deny, $subject, $deny, $deny, $deny],
            [A::StartedProviderOperation, $system, $system, $system, $system, $system],
        ];

        self::assertSame(A::cases(), array_column($rows, 0));
        $statuses = [S::Pending, S::Active, S::Suspended, S::Blocked, S::RiskFrozen];
        self::assertSame(S::cases(), $statuses);
        foreach ($rows as $row) {
            foreach ($statuses as $i => $status) {
                self::assertSame($row[$i + 1], AgentCapabilityGate::disposition($status, $row[0]), $row[0]->name.' / '.$status->value);
            }
        }
    }
}
