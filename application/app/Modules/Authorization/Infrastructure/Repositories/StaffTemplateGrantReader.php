<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffRoleTemplate;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Compare one platform-provided template to security/13 before tenant cloning and boundary intersection. */
final readonly class StaffTemplateGrantReader
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    /**
     * Null denotes an absent platform template. Unknown grants require their separate catalog owners.
     * @return array{missing: list<string>, unexpectedFixed: list<string>, outsideFixedCatalog: int}|null
     */
    public function inspect(TenantStaffRoleTemplate $template, int $rowBudget = 1024): ?array
    {
        if ($rowBudget < 1 || $rowBudget === PHP_INT_MAX) {
            throw new InvalidArgumentException('Invalid role grant read budget.');
        }
        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            static function (Connection $primary) use ($template, $rowBudget): ?array {
                $rows = $primary->select(<<<'SQL'
                    SELECT id, name, is_template, active, cloned_from_role_id FROM public.roles
                    WHERE tenant_id IS NULL AND name = ? LIMIT 2
                    SQL, [$template->sourceName()], false);
                if ($rows === []) {
                    return null;
                }
                $role = $rows[0];
                if (count($rows) !== 1 || $role->name !== $template->sourceName()
                    || !in_array($role->is_template, [true, 1, '1'], true) || !in_array($role->active, [true, 1, '1'], true)
                    || $role->cloned_from_role_id !== null || filter_var($role->id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]) === false) {
                    throw new UnexpectedValueException('Invalid global template identity.');
                }
                $grants = $primary->select(<<<'SQL'
                    SELECT p.key, p.saas_only FROM public.role_permissions rp
                    LEFT JOIN public.permissions p ON p.id = rp.permission_id
                    WHERE rp.role_id = ? LIMIT ?
                    SQL, [$role->id, $rowBudget + 1], false);
                if (count($grants) > $rowBudget) {
                    throw new UnexpectedValueException('Incomplete role grant observation.');
                }
                $present = [];
                foreach ($grants as $grant) {
                    if (!is_string($grant->key) || trim($grant->key) === '' || isset($present[$grant->key])
                        || !in_array($grant->saas_only, [false, 0, '0'], true)) {
                        throw new UnexpectedValueException('Invalid template permission row.');
                    }
                    $present[$grant->key] = true;
                }
                $fixed = [...TenantStaffRoleTemplate::allocatedKeys(), 'settings.notifications.edit'];
                $expected = $template->fixedDefaults();
                $assigned = array_keys($present);
                return [
                    'missing' => array_values(array_diff($expected, $assigned)),
                    'unexpectedFixed' => array_values(array_intersect(array_diff($fixed, $expected), $assigned)),
                    'outsideFixedCatalog' => count(array_diff($assigned, $fixed)),
                ];
            }
        );
    }
}
