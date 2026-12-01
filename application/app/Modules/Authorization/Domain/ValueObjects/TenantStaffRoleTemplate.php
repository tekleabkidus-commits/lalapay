<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;

/** Tenant staff template codes from security/13 §3. SaaS and agent identities have separate contracts. */
enum TenantStaffRoleTemplate: string
{
    case Owner = 'OWN';
    case Admin = 'ADM';
    case Finance = 'FIN';
    case AgentManager = 'AGM';
    case Risk = 'RSK';
    case Support = 'SUP';
    case Reporting = 'RPT';
    case ReadOnly = 'RO';

    /** Fixed tenant-staff allocations, in security/13 §§4, 7, 12 and 12.1 order. */
    private const GRANTS = [
        'deposits.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'deposits.view_details' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'deposits.view_pending' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'deposits.view_confirmed' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'deposits.view_expired' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'deposits.view_payment_not_found' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'deposits.view_player_details' => ['OWN', 'RSK', 'SUP'],
        'deposits.view_payment_proof' => ['OWN', 'RSK', 'SUP'],
        'deposits.export' => ['OWN', 'FIN', 'RPT'],
        'customized_deposits.export' => ['OWN', 'FIN', 'RPT'],
        'manual_deposits.export' => ['OWN', 'FIN', 'RPT'],
        'deposits.resolve_on_behalf_confirm' => ['OWN', 'FIN', 'RSK'],
        'deposits.resolve_on_behalf_pnf' => ['OWN', 'RSK', 'SUP'],
        'customized_deposits.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'customized_deposits.view_details' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'manual_deposits.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'manual_deposits.view_related_transaction' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawals.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawals.view_details' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawals.view_pending' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawals.view_confirmed' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawals.view_cancelled' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawals.view_sensitive' => ['OWN', 'RSK', 'SUP'],
        'withdrawals.export' => ['OWN', 'FIN', 'RPT'],
        'withdrawals.cancel' => ['OWN', 'AGM', 'RSK', 'SUP'],
        'withdrawals.reassign' => ['OWN', 'AGM', 'RSK', 'SUP'],
        'withdrawals.freeze' => ['OWN', 'RSK', 'SUP'],
        'withdrawals.resolve_frozen_paid' => ['OWN', 'FIN', 'RSK'],
        'withdrawals.resolve_frozen_unpaid_redirect' => ['OWN', 'FIN', 'RSK'],
        'withdrawals.resolve_frozen_unpaid_cancel' => ['OWN', 'FIN', 'RSK'],
        'withdrawals.resolve_post_payout_exception' => ['OWN', 'FIN', 'RSK'],
        'withdrawal_reasons.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'withdrawal_reasons.create' => ['OWN', 'ADM', 'AGM'],
        'withdrawal_reasons.edit' => ['OWN', 'ADM', 'AGM'],
        'withdrawal_reasons.activate_deactivate' => ['OWN', 'ADM', 'AGM'],
        'withdrawal_reasons.reorder' => ['OWN', 'ADM', 'AGM'],
        'withdrawal_reasons.configure_action' => ['OWN', 'RSK'],
        'withdrawal_reasons.configure_performance_impact' => ['OWN', 'RSK'],
        'agents.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'agents.view_activity' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'agents.view_performance' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'agents.create' => ['OWN', 'ADM', 'AGM'],
        'agents.edit' => ['OWN', 'ADM', 'AGM'],
        'agents.activate' => ['OWN', 'ADM', 'AGM'],
        'agents.suspend' => ['OWN', 'ADM', 'AGM'],
        'agents.block' => ['OWN', 'RSK'],
        'agents.risk_freeze' => ['OWN', 'RSK'],
        'agents.release_risk_freeze' => ['OWN', 'RSK'],
        'agents.view_balance' => ['OWN', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT'],
        'agents.view_ledger' => ['OWN', 'FIN', 'AGM', 'RSK', 'RPT'],
        'agents.topup_balance' => ['OWN', 'FIN'],
        'agents.deduct_balance' => ['OWN', 'FIN'],
        'agents.reparent' => ['OWN', 'AGM'],
        'agents.limits.override' => ['OWN', 'AGM', 'RSK'],
        'agents.override_ranking' => ['OWN', 'AGM'],
        'agent_payment_accounts.view' => ['OWN', 'ADM', 'AGM', 'RSK', 'SUP'],
        'agent_payment_accounts.view_history' => ['OWN', 'ADM', 'AGM', 'RSK', 'SUP'],
        'agent_payment_accounts.add' => ['OWN', 'AGM'],
        'agent_payment_accounts.edit' => ['OWN', 'AGM'],
        'agent_payment_accounts.remove' => ['OWN', 'AGM'],
        'agent_payment_accounts.activate' => ['OWN', 'AGM'],
        'agent_payment_accounts.deactivate' => ['OWN', 'AGM'],
        'agent_payment_accounts.approve' => ['OWN', 'RSK'],
        'ledger.adjust' => ['OWN', 'FIN'],
        'ledger.reverse' => ['OWN', 'RSK'],
        'ledger.create_pending_reversal' => ['OWN', 'RSK'],
        'ledger.export' => ['OWN', 'FIN', 'RPT'],
        'commission.view' => ['OWN', 'FIN', 'AGM', 'RPT'],
        'commission.post' => ['OWN', 'FIN'],
        'ranking.view' => ['OWN', 'ADM', 'AGM', 'RSK', 'RPT', 'RO'],
        'ranking.view_scores' => ['OWN', 'ADM', 'AGM', 'RSK', 'RPT'],
        'ranking.view_history' => ['OWN', 'ADM', 'AGM', 'RSK', 'RPT'],
        'ranking.simulate' => ['OWN', 'ADM', 'AGM', 'RSK', 'RPT'],
        'ranking.configure_weights' => ['OWN', 'ADM'],
        'ranking.configure_schedule' => ['OWN', 'ADM'],
        'ranking.configure_timezone' => ['OWN', 'ADM'],
        'ranking.configure_confidence' => ['OWN', 'ADM'],
        'ranking.restore_defaults' => ['OWN', 'ADM'],
        'ranking.run_now' => ['OWN', 'AGM'],
        'ranking.override_agent' => ['OWN', 'AGM'],
        'ranking.remove_override' => ['OWN', 'AGM'],
        'ranking.export' => ['OWN', 'AGM', 'RPT'],
        'routing.view' => ['OWN', 'ADM', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'presence.view' => ['OWN', 'ADM', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'routing.configure_deposit' => ['OWN', 'ADM', 'AGM'],
        'routing.configure_withdrawal' => ['OWN', 'ADM', 'AGM'],
        'routing.configure_capacity' => ['OWN', 'ADM', 'AGM'],
        'routing.configure_timeouts' => ['OWN', 'ADM', 'AGM'],
        'routing.configure_reassignment' => ['OWN', 'ADM', 'AGM'],
        'routing.restore_defaults' => ['OWN', 'ADM', 'AGM'],
        'presence.configure' => ['OWN', 'ADM', 'AGM'],
        'fraud.rules.view' => ['OWN', 'AGM', 'RSK', 'SUP', 'RPT'],
        'fraud.rules.edit' => ['OWN', 'RSK'],
        'fraud.thresholds.edit' => ['OWN', 'RSK'],
        'fraud.flag_agent' => ['OWN', 'RSK'],
        'fraud.flag_transaction' => ['OWN', 'RSK', 'SUP'],
        'fraud.export' => ['OWN', 'RSK', 'RPT'],
        'audit.view_operational' => ['OWN', 'AGM', 'RSK', 'SUP'],
        'audit.view_financial' => ['OWN', 'FIN', 'RSK'],
        'audit.view_permission' => ['OWN', 'ADM'],
        'audit.view_configuration' => ['OWN', 'ADM', 'AGM'],
        'audit.view_ranking' => ['OWN', 'AGM'],
        'audit.view_api' => ['OWN', 'ADM'],
        'support_lookup.view' => ['OWN', 'FIN', 'AGM', 'RSK', 'SUP'],
        'support_lookup.view_sensitive' => ['OWN', 'RSK', 'SUP'],
        'integrations.view' => ['OWN', 'ADM'],
        'integrations.logs.view' => ['OWN', 'ADM'],
        'integrations.test' => ['OWN', 'ADM'],
        'integrations.credentials.view_metadata' => ['OWN', 'ADM'],
        'integrations.webhooks.view' => ['OWN', 'ADM'],
        'integrations.create' => ['OWN', 'ADM'],
        'integrations.edit' => ['OWN', 'ADM'],
        'integrations.disable' => ['OWN', 'ADM'],
        'integrations.credentials.rotate' => ['OWN', 'ADM'],
        'integrations.credentials.revoke' => ['OWN', 'ADM'],
        'integrations.webhooks.edit' => ['OWN', 'ADM'],
        'telegram.view_configuration' => ['OWN', 'ADM', 'AGM', 'SUP'],
        'telegram.test_bot' => ['OWN', 'ADM', 'AGM', 'SUP'],
        'telegram.view_agent_connections' => ['OWN', 'ADM', 'AGM', 'SUP'],
        'telegram.view_delivery_logs' => ['OWN', 'ADM', 'AGM', 'SUP'],
        'telegram.edit_bot' => ['OWN', 'ADM'],
        'telegram.configure_notifications' => ['OWN', 'ADM'],
        'telegram.disconnect_agent' => ['OWN', 'ADM', 'AGM', 'SUP'],
        'notifications.configure' => ['OWN', 'ADM'],
        'settings.branding.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
        'settings.financial.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
        'settings.routing.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
        'settings.presence.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
        'settings.limits.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
        'settings.notifications.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
        'settings.branding.edit' => ['OWN', 'ADM'],
        'settings.financial.edit' => ['OWN', 'FIN'],
        'settings.routing.edit' => ['OWN', 'ADM', 'AGM'],
        'settings.presence.edit' => ['OWN', 'ADM', 'AGM'],
        'settings.limits.edit' => ['OWN', 'FIN', 'AGM'],
        'roles.manage' => ['OWN', 'ADM'],
        'users.manage' => ['OWN', 'ADM'],
        'users.manage_overrides' => ['OWN', 'ADM'],
        'emergency.activate' => ['OWN', 'ADM', 'RSK'],
        'emergency.deactivate' => ['OWN', 'ADM', 'RSK'],
        'settings.features.edit' => ['OWN', 'ADM'],
        'reports.float_control.view' => ['OWN', 'FIN', 'RSK', 'RPT'],
        'reports.float_control.export' => ['OWN', 'FIN', 'RPT'],
        'funding_requests.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT', 'RO'],
        'funding_requests.review' => ['OWN', 'FIN', 'AGM', 'SUP'],
        'funding_requests.approve' => ['OWN', 'FIN'],
        'debt_writeoffs.view' => ['OWN', 'FIN', 'RSK', 'RPT'],
        'debt_writeoffs.propose' => ['OWN', 'FIN', 'RSK'],
        'debt_writeoffs.approve' => ['OWN', 'FIN', 'RSK'],
        'debt_writeoffs.policy.manage' => ['OWN'],
        'debt_writeoffs.record_recovery' => ['OWN', 'FIN', 'RSK'],
        'float_transfers.view' => ['OWN', 'FIN', 'AGM', 'RSK', 'RPT'],
        'float_transfers.correct' => ['OWN', 'FIN', 'RSK'],
        'reports.statements.correct' => ['OWN', 'FIN', 'RSK'],
    ];

    public function sourceName(): string
    {
        return match ($this) {
            self::Owner => 'Tenant Owner',
            self::Admin => 'Tenant Admin',
            self::Finance => 'Finance Manager',
            self::AgentManager => 'Agent Manager',
            self::Risk => 'Risk/Fraud Manager',
            self::Support => 'Support',
            self::Reporting => 'Reporting User',
            self::ReadOnly => 'Read Only',
        };
    }

    /** @return list<string> Named defaults before tenant-specific intersection. */
    public function fixedDefaults(): array
    {
        return array_keys(array_filter(self::GRANTS, fn (array $roles): bool => in_array($this->value, $roles, true)));
    }

    /** @return list<string> Explicit staff permissions assigned by the source matrix. */
    public static function allocatedKeys(): array
    {
        return array_keys(self::GRANTS);
    }

    /**
     * Preview only explicit defaults for keys in both the platform catalog and the current tenant ceiling.
     * Config-generated report and fraud-page keys require a catalog-owner mapping.
     * @param list<string> $platformGrantable
     * @return list<string>
     */
    public function clonePreview(TenantId $tenant, array $platformGrantable, ?TenantPermissionCeiling $ceiling): array
    {
        if ($ceiling === null) {
            return [];
        }
        $grants = [];
        foreach (array_unique($platformGrantable) as $key) {
            if (in_array($this->value, self::GRANTS[$key] ?? [], true) && $ceiling->includesKey($tenant, $key)) {
                $grants[] = $key;
            }
        }

        return $grants;
    }
}
