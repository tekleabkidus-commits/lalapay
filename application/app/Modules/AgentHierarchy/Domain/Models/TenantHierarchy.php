<?php

declare(strict_types=1);

namespace App\Modules\AgentHierarchy\Domain\Models;

use App\Kernel\Tenancy\TenantId;
use DomainException;

/** A single tenant's current parent map. Supplied IDs are local to this snapshot. */
final readonly class TenantHierarchy
{
    private int $deepestLevel;

    /** @var array<int,int|null> */
    private array $parents;

    /** @param array<array-key,mixed> $parents */
    public function __construct(public TenantId $tenant, array $parents)
    {
        $validated = [];
        foreach ($parents as $agent => $parent) {
            if (!is_int($agent) || $agent < 1
                || ($parent !== null && (!is_int($parent) || !array_key_exists($parent, $parents)))) {
                throw new DomainException('Hierarchy requires a complete same-tenant parent map.');
            }
            $validated[$agent] = $parent;
        }
        $this->parents = $validated;
        $depths = self::depths($validated);
        $this->deepestLevel = $depths === [] ? 0 : max($depths);
    }

    /**
     * Validate the proposed complete forest, including the descendants the move would carry.
     * A top-level agent occupies level one. No permission or mutation is granted by this calculation.
     */
    public function withParent(int $child, ?int $newParent, bool $multiLevelEnabled = false, int $maximumLevels = 2): self
    {
        if ($maximumLevels < 1 || !array_key_exists($child, $this->parents)
            || ($newParent !== null && !array_key_exists($newParent, $this->parents))) {
            throw new DomainException('Invalid hierarchy policy or unknown agent in this tenant.');
        }
        $proposed = $this->parents;
        $proposed[$child] = $newParent;
        $candidate = new self($this->tenant, $proposed);
        $allowed = $multiLevelEnabled ? $maximumLevels : min(2, $maximumLevels);
        if ($candidate->deepestLevel > $allowed) {
            throw new DomainException('Reparenting would exceed the permitted hierarchy depth.');
        }

        return $candidate;
    }

    /** @return list<int> All descendants, excluding the selected agent. */
    public function descendantIds(int $agentId): array
    {
        if (!array_key_exists($agentId, $this->parents)) {
            throw new DomainException('Unknown hierarchy root in this tenant.');
        }
        $children = [];
        foreach ($this->parents as $child => $parent) {
            if ($parent !== null) {
                $children[$parent][] = $child;
            }
        }
        $queue = $children[$agentId] ?? [];
        for ($i = 0; $i < count($queue); ++$i) {
            foreach ($children[$queue[$i]] ?? [] as $child) {
                $queue[] = $child;
            }
        }
        sort($queue, SORT_REGULAR);
        return $queue;
    }

    /**
     * @param array<int,int|null> $parents
     * @return array<int,int>
     */
    private static function depths(array $parents): array
    {
        $depths = [];
        foreach ($parents as $agent => $_) {
            $cursor = $agent;
            $path = [];
            while ($cursor !== null && !isset($depths[$cursor])) {
                if (isset($path[$cursor])) {
                    throw new DomainException('Hierarchy contains a cycle.');
                }
                $path[$cursor] = true;
                $cursor = $parents[$cursor];
            }
            $level = $cursor === null ? 0 : $depths[$cursor];
            foreach (array_reverse(array_keys($path)) as $member) {
                $depths[$member] = ++$level;
            }
        }
        return $depths;
    }
}
