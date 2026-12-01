<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffRoleTemplate;
use Illuminate\Database\Connection;
use UnexpectedValueException;

/** Offline parity check for explicitly named tenant-staff keys (security/13 §§4, 7, 12). */
final readonly class FixedStaffCatalogReader
{
    // Names superseded by the canonical expansion in security/13 §7.
    private const SHORTHAND = [
        'deposits.resolve_on_behalf', 'agent_accounts.view', 'agent_accounts.manage', 'agent_accounts.approve',
        'fraud.configure_rules', 'fraud.manage_flags', 'fraud.view', 'ranking.override', 'routing.configure',
        'telegram.configure', 'agents.hierarchy.manage', 'float.view', 'ledger.view', 'deposits.view_sensitive',
    ];

    public function __construct(private Connection $connection, private TenantContext $context) {}

    /**
     * Verifies membership and tenant realm for fixed keys. Generated report/page permissions, agent and SaaS
     * catalogs remain separate. Dangerous flags are checked for the typed permissions used by the staff resolver. No stored grant or role is inferred here.
     * @return array{missing: list<string>, invalid: list<string>, shorthand: list<string>}
     */
    public function inspect(): array
    {
        // security/13 §7 registers this settings key even though §4 assigns it to no template.
        $required = [...TenantStaffRoleTemplate::allocatedKeys(), 'settings.notifications.edit'];
        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            static function (Connection $primary) use ($required): array {
                $keys = [...$required, ...self::SHORTHAND];
                $rows = $primary->table('public.permissions')->whereIn('key', $keys)->useWritePdo()
                    ->limit(count($keys) + 1)->get(['key', 'saas_only', 'dangerous']);
                if (count($rows) > count($keys)) {
                    throw new UnexpectedValueException('Permission catalog exceeded its unique-key bound.');
                }
                $seen = $invalid = $aliases = [];
                foreach ($rows as $row) {
                    if (!is_string($row->key) || !in_array($row->key, $keys, true)) {
                        throw new UnexpectedValueException('Catalog lookup returned a different stored key.');
                    }
                    if (in_array($row->key, self::SHORTHAND, true)) {
                        $aliases[$row->key] = true;
                    } elseif (isset($seen[$row->key]) || !in_array($row->saas_only, [false, 0, '0'], true)
                        || !self::validDangerFlag($row->key, $row->dangerous)) {
                        $invalid[$row->key] = true;
                    }
                    $seen[$row->key] = true;
                }

                return [
                    'missing' => array_values(array_diff($required, array_keys($seen))),
                    'invalid' => array_values(array_intersect($required, array_keys($invalid))),
                    'shorthand' => array_values(array_intersect(self::SHORTHAND, array_keys($aliases))),
                ];
            }
        );
    }

    private static function validDangerFlag(string $key, mixed $value): bool
    {
        $flag = match ($value) {
            true, 1, '1' => true,
            false, 0, '0' => false,
            default => null,
        };
        $expected = TenantStaffPermission::tryFrom($key)?->dangerousClass();
        return $flag !== null && ($expected === null || $flag === $expected);
    }
}
