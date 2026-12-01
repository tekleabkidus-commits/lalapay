<?php

declare(strict_types=1);

namespace App\Modules\AgentHierarchy\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\AgentHierarchy\Domain\Models\TenantHierarchy;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LengthException;
use UnexpectedValueException;

final readonly class CurrentHierarchyReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function observe(int $maximumAgents): TenantHierarchy
    {
        if ($maximumAgents < 1) {
            throw new InvalidArgumentException('Expected a positive agent budget.');
        }
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($maximumAgents): TenantHierarchy {
            $rows = $db->select(<<<'SQL'
                SELECT agent_id, parent_agent_id FROM public.agent_hierarchy_current
                WHERE tenant_id = ? ORDER BY agent_id LIMIT ?
                SQL, [$tenant->value, $maximumAgents === PHP_INT_MAX ? $maximumAgents : $maximumAgents + 1], false);
            if (count($rows) > $maximumAgents) {
                throw new LengthException('Current hierarchy exceeded the observation budget.');
            }
            $parents = [];
            foreach ($rows as $row) {
                $child = HierarchyId::fromStorage($row->agent_id);
                if (array_key_exists($child, $parents)) {
                    throw new UnexpectedValueException('Conflicting current links for an agent.');
                }
                $parents[$child] = $row->parent_agent_id === null ? null : HierarchyId::fromStorage($row->parent_agent_id);
            }

            return new TenantHierarchy($tenant, $parents);
        });
    }
}
