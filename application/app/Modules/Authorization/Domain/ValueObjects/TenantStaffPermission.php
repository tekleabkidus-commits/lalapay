<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

/** Source-backed keys used by these read contracts. No role or default grant is implied. */
enum TenantStaffPermission: string
{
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
    case DebtRecoveryRecord = 'debt_writeoffs.record_recovery';
    /** security/03 §§3,14–14.1. The feature-edit action also depends on the specific key. */
    public function dangerousClass(): bool
    {
        return match ($this) {
            self::AgentView, self::FloatTransferView, self::DebtWriteOffView => false,
            self::FloatTransferCorrect, self::FeatureEdit, self::AgentRiskFreeze, self::StatementCorrect,
            self::DebtPolicyManage, self::DebtWriteOffPropose, self::DebtWriteOffApprove, self::DebtRecoveryRecord => true,
        };
    }
}
