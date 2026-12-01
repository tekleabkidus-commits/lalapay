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
}
