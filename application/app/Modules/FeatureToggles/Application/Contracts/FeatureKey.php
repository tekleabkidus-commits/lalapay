<?php

declare(strict_types=1);

namespace App\Modules\FeatureToggles\Application\Contracts;

/** Frozen domains/28 §3. Defaults are initial provisioning values. */
enum FeatureKey: string
{
    case ManualDeposits = 'manual_deposits';
    case DepositProofUpload = 'deposit_proof_upload';
    case OutboundWebhooks = 'outbound_webhooks';
    case TelegramNotifications = 'telegram_notifications';
    case PspCallbackDeposits = 'psp_callback_deposits';
    case WithdrawalPayoutProofRequired = 'withdrawal_payout_proof_required';
    case PlayerWithdrawalCancel = 'player_withdrawal_cancel';
    case AgentTopupRequests = 'agent_topup_requests';
    case AgentCashoutRequests = 'agent_cashout_requests';
    case ParentSubagentTransfers = 'parent_subagent_transfers';
    case TenantReconciliationFeed = 'tenant_reconciliation_feed';

    public function defaultEnabled(): bool
    {
        return match ($this) {
            self::DepositProofUpload, self::OutboundWebhooks, self::TelegramNotifications,
            self::PlayerWithdrawalCancel, self::TenantReconciliationFeed => true,
            default => false,
        };
    }

    public function requiresAgentAllowance(): bool
    {
        return match ($this) {
            self::ManualDeposits, self::TelegramNotifications, self::AgentTopupRequests,
            self::AgentCashoutRequests, self::ParentSubagentTransfers => true,
            default => false,
        };
    }
}
