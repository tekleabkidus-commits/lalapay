<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Domain\ValueObjects\TenantPermissionCeiling;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffRoleTemplate as Template;
use PHPUnit\Framework\TestCase;

final class RoleTemplatePreviewTest extends TestCase
{
    public function test_extension_matrix_matches_every_staff_template_and_excludes_other_realms(): void
    {
        $tenant = TenantId::fromInt(7);
        $expected = [
            'debt_writeoffs.view' => ['OWN','FIN','RSK','RPT'],
            'debt_writeoffs.propose' => ['OWN','FIN','RSK'],
            'debt_writeoffs.approve' => ['OWN','FIN','RSK'],
            'debt_writeoffs.policy.manage' => ['OWN'],
            'debt_writeoffs.record_recovery' => ['OWN','FIN','RSK'],
            'float_transfers.view' => ['OWN','FIN','AGM','RSK','RPT'],
            'float_transfers.correct' => ['OWN','FIN','RSK'],
            'reports.statements.correct' => ['OWN','FIN','RSK'],
        ];
        $keys = array_keys($expected);
        $ceiling = new TenantPermissionCeiling($tenant, $keys);
        foreach (Template::cases() as $template) {
            $actual = $template->clonePreview($tenant, $keys, $ceiling);
            foreach ($keys as $key) {
                self::assertSame(in_array($template->value, $expected[$key], true), in_array($key, $actual, true));
            }
        }
        foreach (['AGT', 'SUB', 'SAAS'] as $foreign) {
            self::assertNull(Template::tryFrom($foreign));
        }
    }

    public function test_clone_preview_intersects_both_boundaries_and_the_exact_execution_binding(): void
    {
        $tenant = TenantId::fromInt(7);
        $view = 'debt_writeoffs.view';
        $correct = 'float_transfers.correct';
        $ceiling = new TenantPermissionCeiling($tenant, [$view, $correct]);
        self::assertSame([$view], Template::Owner->clonePreview($tenant, [$view], $ceiling));
        self::assertSame([], Template::Owner->clonePreview($tenant, [$view], null));
        self::assertSame([], Template::Owner->clonePreview(TenantId::fromInt(7), [$view], $ceiling));
        self::assertSame([], Template::Owner->clonePreview($tenant, ['debt_writeoffs.policy.manage'], $ceiling));
    }

    public function test_qualified_cells_and_generated_families_stay_within_the_source_matrix(): void
    {
        $expected = [
            'agents.view_balance' => ['OWN', 'FIN', 'AGM', 'RSK', 'SUP', 'RPT'],
            'agents.view_ledger' => ['OWN', 'FIN', 'AGM', 'RSK', 'RPT'],
            'agents.limits.override' => ['OWN', 'AGM', 'RSK'],
            'agents.reparent' => ['OWN', 'AGM'],
            'ranking.view' => ['OWN', 'ADM', 'AGM', 'RSK', 'RPT', 'RO'],
            'ranking.view_history' => ['OWN', 'ADM', 'AGM', 'RSK', 'RPT'],
            'commission.post' => ['OWN', 'FIN'],
            'fraud.flag_agent' => ['OWN', 'RSK'],
            'fraud.flag_transaction' => ['OWN', 'RSK', 'SUP'],
            'audit.view_operational' => ['OWN', 'AGM', 'RSK', 'SUP'],
            'audit.view_permission' => ['OWN', 'ADM'],
            'support_lookup.view_sensitive' => ['OWN', 'RSK', 'SUP'],
            'telegram.disconnect_agent' => ['OWN', 'ADM', 'AGM', 'SUP'],
            'telegram.configure_notifications' => ['OWN', 'ADM'],
            'settings.routing.edit' => ['OWN', 'ADM', 'AGM'],
            'settings.financial.edit' => ['OWN', 'FIN'],
            'settings.notifications.view' => ['OWN', 'ADM', 'FIN', 'AGM', 'RSK', 'SUP', 'RO'],
            'funding_requests.review' => ['OWN', 'FIN', 'AGM', 'SUP'],
            'funding_requests.approve' => ['OWN', 'FIN'],
            'reports.float_control.view' => ['OWN', 'FIN', 'RSK', 'RPT'],
            'reports.float_control.export' => ['OWN', 'FIN', 'RPT'],
            'settings.notifications.edit' => [],
            'reports.unknown.view' => [],
            'fraud.unknown.view' => [],
            'reports.export' => [],
            'saas.tenants.create' => [],
            'manual_deposits.create' => [],
            'deposits.resolve_on_behalf' => [],
            'agent_accounts.approve' => [],
        ];
        $tenant = TenantId::fromInt(7);
        $keys = array_keys($expected);
        $ceiling = new TenantPermissionCeiling($tenant, $keys);
        foreach (Template::cases() as $template) {
            $actual = $template->clonePreview($tenant, $keys, $ceiling);
            foreach ($expected as $key => $holders) {
                self::assertSame(in_array($template->value, $holders, true), in_array($key, $actual, true), $template->value . ' ' . $key);
            }
        }
    }
}
