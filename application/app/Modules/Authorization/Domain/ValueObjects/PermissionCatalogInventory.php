<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Owner-supplied report ID/§4 role-family classifications and fraud page IDs for this observation. */
final readonly class PermissionCatalogInventory
{
    /** Security/03 §§3,7,14 and security/13 §12. Null means no specific dangerous flag is asserted here. */
    public const SAAS = [
        'saas.iframe.configure'=>true, 'saas.providers.configure'=>true, 'saas.capabilities.configure'=>true,
        'saas.protected_reasons.manage'=>true, 'saas.grant_boundaries.manage'=>true, 'saas.feature_boundaries.manage'=>true,
        'saas.emergency.platform'=>true, 'saas.impersonate'=>true, 'saas.methods.catalog'=>null,
        'saas.health.view'=>null, 'cross_tenant.fraud_analytics'=>null, 'cross_tenant.health'=>null,
        'saas.business_metrics.view'=>false, 'saas.commercial_metrics.view'=>false, 'cross_tenant.business_metrics'=>false,
    ];

    public const AGENT = [
        'manual_deposits.create'=>true, 'funding_requests.create'=>null, 'agent_float.transfer_to_child'=>null,
    ];

    /** @var array<string, list<string>> */
    private array $generatedRoles;
    /** @var array<string, bool> */
    public array $generatedDanger;

    /**
     * @param array<string, list<string>> $reportRoleFamilies
     * An empty list explicitly assigns none of the four conditional role families to that report.
     * @param list<string> $fraudPages
     */
    public function __construct(public TenantId $tenant, array $reportRoleFamilies, array $fraudPages)
    {
        $roles = $danger = [];
        foreach ($reportRoleFamilies as $id => $families) {
            self::validateId($id);
            $view = ['OWN', 'ADM', 'RPT', 'RO'];
            $export = ['OWN', 'RPT'];
            foreach ($families as $family) {
                $holder = match ($family) {
                    'financial' => 'FIN', 'performance' => 'AGM', 'risk' => 'RSK', 'operations' => 'SUP',
                    default => throw new InvalidArgumentException('Unresolved report role family.'),
                };
                if (in_array($holder, $view, true)) {
                    throw new InvalidArgumentException('Duplicate report role family.');
                }
                $view[] = $holder;
                if ($holder === 'FIN') {
                    $export[] = $holder;
                }
            }
            $roles["reports.{$id}.view"] = $view;
            $roles["reports.{$id}.export"] = $export;
            $danger["reports.{$id}.view"] = false;
            $danger["reports.{$id}.export"] = true;
        }
        foreach ($fraudPages as $page) {
            self::validateId($page);
            $key = "fraud.{$page}.view";
            if (isset($roles[$key])) {
                throw new InvalidArgumentException('Duplicate fraud page.');
            }
            $roles[$key] = ['OWN', 'AGM', 'RSK', 'SUP', 'RPT'];
            $danger[$key] = false;
        }
        $this->generatedRoles = $roles;
        $this->generatedDanger = $danger;
    }

    /** @return list<string> Registered fixed tenant-staff keys, including the unassigned notifications setting. */
    public static function fixedStaffKeys(): array
    {
        return [...TenantStaffRoleTemplate::allocatedKeys(), 'settings.notifications.edit'];
    }

    /** @return list<string> Includes specific named exceptions such as reports.float_control.view. */
    public function expectedStaffGrants(TenantStaffRoleTemplate $template): array
    {
        $fixed = array_flip(TenantStaffRoleTemplate::allocatedKeys());
        $expected = $template->fixedDefaults();
        foreach ($this->generatedRoles as $key => $roles) {
            if (!isset($fixed[$key]) && in_array($template->value, $roles, true)) {
                $expected[] = $key;
            }
        }

        return $expected;
    }

    private static function validateId(mixed $id): void
    {
        if (!is_string($id) || preg_match('/\A[a-z0-9][a-z0-9_-]*\z/', $id) !== 1) {
            throw new InvalidArgumentException('Catalog ID must be a concrete permission segment.');
        }
    }
}
