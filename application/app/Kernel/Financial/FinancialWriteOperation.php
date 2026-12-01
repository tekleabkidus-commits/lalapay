<?php

declare(strict_types=1);

namespace App\Kernel\Financial;

/** Known operation paths with explicit source owners, for offline admission planning. */
enum FinancialWriteOperation
{
    case StaffKeyedTopup;
    case PlayerDepositCreation;
    case PlayerWithdrawalCreation;
    case PlayerWithdrawalCancel;
    case StaffOnBehalfDepositConfirmation;
    case FundingProofSubmission;
    case FundingProofBlocklisting;
    case AgentReparent;
    case ParentSubAgentTransfer;
    case StaffFullTransferCorrection;

    /**
     * The shared tenant report gate always precedes this phase. The only ordering
     * stated here is the tenant-before-actor sequence in domains/24 §6.
     *
     * @return list<FinancialOperationGateFamily>
     */
    public function operationGateFamilies(): array
    {
        return match ($this) {
            // backend/04 Flow 17 staff-keyed variant enters directly at account locking.
            self::StaffKeyedTopup => [],
            // domains/24 §§5.1,6 and domains/27 §4.
            self::PlayerDepositCreation, self::PlayerWithdrawalCreation, self::PlayerWithdrawalCancel => [
                FinancialOperationGateFamily::Player,
            ],
            // domains/24 §6 and backend/04 Flows 2–4 staff actor variants.
            self::StaffOnBehalfDepositConfirmation => [
                FinancialOperationGateFamily::TenantOnBehalf,
                FinancialOperationGateFamily::StaffOnBehalf,
            ],
            // domains/29 §§6,15 and database/02 §5.16.
            self::FundingProofSubmission, self::FundingProofBlocklisting => [
                FinancialOperationGateFamily::FundingProofDigest,
            ],
            // domains/03 §3, domains/31 §4 and backend/04 Flow 25.
            self::AgentReparent, self::ParentSubAgentTransfer, self::StaffFullTransferCorrection => [
                FinancialOperationGateFamily::AgentHierarchy,
            ],
        };
    }
}
