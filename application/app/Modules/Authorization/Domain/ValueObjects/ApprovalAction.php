<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

/** Release 2.0 action bindings from database/07 §§16–17.1 and security/03 §14. */
enum ApprovalAction: string
{
    case DebtPolicy = 'DEBT_POLICY_APPROVE';
    case DebtWriteOff = 'DEBT_WRITE_OFF';
    case DebtRecovery = 'DEBT_EXTERNAL_RECOVERY';
    case TransferCorrection = 'TRANSFER_CORRECTION';
    case TransferRiskPolicy = 'TRANSFER_POLICY_APPROVE';
    case StatementCorrection = 'STATEMENT_CORRECTION';

    public function permission(): TenantStaffPermission
    {
        return match ($this) {
            self::DebtPolicy => TenantStaffPermission::DebtPolicyManage,
            self::DebtWriteOff => TenantStaffPermission::DebtWriteOffApprove,
            self::DebtRecovery => TenantStaffPermission::DebtRecoveryRecord,
            self::TransferCorrection => TenantStaffPermission::FloatTransferCorrect,
            self::TransferRiskPolicy => TenantStaffPermission::FeatureEdit,
            self::StatementCorrection => TenantStaffPermission::StatementCorrect,
        };
    }
}
