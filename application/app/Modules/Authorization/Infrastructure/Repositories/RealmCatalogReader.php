<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Authorization\Domain\ValueObjects\PermissionCatalogInventory;
use Illuminate\Database\Connection;
use UnexpectedValueException;

/** Offline key and metadata parity against the named realm register and the supplied owner inventories. */
final readonly class RealmCatalogReader
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    /** @return array{missing: list<string>, invalid: list<string>} */
    public function inspect(PermissionCatalogInventory $inventory): array
    {
        $this->context->assertBinding($inventory->tenant);

        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            static function (Connection $primary) use ($inventory): array {
                $expected = $inventory->generatedDanger + PermissionCatalogInventory::SAAS + PermissionCatalogInventory::AGENT;
                $seen = $invalid = [];
                foreach (array_chunk(array_keys($expected), 200) as $keys) {
                    $rows = $primary->table('public.permissions')->whereIn('key', $keys)->useWritePdo()
                        ->limit(count($keys) + 1)->get(['key', 'saas_only', 'dangerous']);
                    if ($rows->count() > count($keys)) {
                        throw new UnexpectedValueException('Catalog observation exceeded its unique-key bound.');
                    }
                    foreach ($rows as $row) {
                        $key = $row->key;
                        if (!is_string($key) || !in_array($key, $keys, true)) {
                            throw new UnexpectedValueException('Different stored permission key.');
                        }
                        $dangerous = self::boolean($row->dangerous);
                        if (isset($seen[$key]) || self::boolean($row->saas_only) !== array_key_exists($key, PermissionCatalogInventory::SAAS)
                            || $dangerous === null || ($expected[$key] !== null && $dangerous !== $expected[$key])) {
                            $invalid[$key] = true;
                        }
                        $seen[$key] = true;
                    }
                }
                return ['missing'=>array_keys(array_diff_key($expected, $seen)), 'invalid'=>array_keys($invalid)];
            }
        );
    }

    private static function boolean(mixed $value): ?bool
    {
        return match ($value) {
            true, 1, '1' => true, false, 0, '0' => false, default => null,
        };
    }
}
