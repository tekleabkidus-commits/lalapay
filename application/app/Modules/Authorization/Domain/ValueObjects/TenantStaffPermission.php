<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

/** Source-backed keys used by these read contracts. No role or default grant is implied. */
enum TenantStaffPermission: string
{
    case ConfirmOnBehalf = 'deposits.resolve_on_behalf_confirm';
    case FrozenPaid = 'withdrawals.resolve_frozen_paid';
    case FrozenUnpaidRedirect = 'withdrawals.resolve_frozen_unpaid_redirect';
    case FrozenUnpaidCancel = 'withdrawals.resolve_frozen_unpaid_cancel';
    case PostPayoutException = 'withdrawals.resolve_post_payout_exception';
    case EmergencyActivate = 'emergency.activate';
    case AgentView = 'agents.view';
    case FloatTransferView = 'float_transfers.view';
    case FloatTransferCorrect = 'float_transfers.correct';
    case FeatureEdit = 'settings.features.edit';
    case AgentRiskFreeze = 'agents.risk_freeze';
    case StatementCorrect = 'reports.statements.correct';
    case DebtPolicyManage = 'debt_writeoffs.policy.manage';
    case DebtWriteOffView = 'debt_writeoffs.view';
    case DebtWriteOffPropose = 'debt_writeoffs.propose';
    case DebtWriteOffApprove = 'debt_writeoffs.approve';
    case FundingRequestReview = 'funding_requests.review';
    case DebtRecoveryRecord = 'debt_writeoffs.record_recovery';
    /** security/03 §§3,14–14.1. The feature-edit action also depends on the specific key. */
    public function dangerousClass(): bool
    {
        return match ($this) {
            self::AgentView, self::FloatTransferView, self::DebtWriteOffView, self::FundingRequestReview => false,
            self::ConfirmOnBehalf, self::FrozenPaid, self::FrozenUnpaidRedirect, self::FrozenUnpaidCancel,
            self::PostPayoutException, self::EmergencyActivate, self::FloatTransferCorrect, self::FeatureEdit, self::AgentRiskFreeze, self::StatementCorrect,
            self::DebtPolicyManage, self::DebtWriteOffPropose, self::DebtWriteOffApprove, self::DebtRecoveryRecord => true,
        };
    }
}
