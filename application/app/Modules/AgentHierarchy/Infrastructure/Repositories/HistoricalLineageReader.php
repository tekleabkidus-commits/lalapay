<?php

declare(strict_types=1);

namespace App\Modules\AgentHierarchy\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\AgentHierarchy\Domain\ValueObjects\HistoricalParentLink;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LengthException;
use UnexpectedValueException;

final readonly class HistoricalLineageReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    /**
     * @return list<HistoricalParentLink> Child first through the root. Empty before the child's first link.
     * The row budget covers all versions inspected across the ancestor chain.
     */
    public function at(int $agentId, DateTimeImmutable $at, int $maximumRows): array
    {
        if ($agentId < 1 || $maximumRows < 1) {
            throw new InvalidArgumentException('Expected a positive agent ID and row budget.');
        }

        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($agentId, $at, $maximumRows): array {
            $chain = [];
            $seen = [];
            $remaining = $maximumRows;
            $versions = [];
            $child = $agentId;
            while ($child !== null) {
                if (isset($seen[$child])) {
                    throw new UnexpectedValueException('Cycle in the historical ancestor chain.');
                }
                $seen[$child] = true;
                $rows = $db->select(<<<'SQL'
                    SELECT id, parent_agent_id, effective_from, effective_to
                    FROM public.agent_hierarchy_history WHERE tenant_id = ? AND agent_id = ?
                    ORDER BY id LIMIT ?
                    SQL, [$tenant->value, $child, $remaining === PHP_INT_MAX ? $remaining : $remaining + 1], false);
                if (count($rows) > $remaining) {
                    throw new LengthException('Historical lineage exceeded the observation budget.');
                }
                $remaining -= count($rows);
                $timeline = [];
                foreach ($rows as $row) {
                    $id = HierarchyId::fromStorage($row->id);
                    if (isset($versions[$id])) {
                        throw new UnexpectedValueException('Duplicate hierarchy history ID.');
                    }
                    $versions[$id] = true;
                    $timeline[] = new HistoricalParentLink($tenant, $id, $child,
                        $row->parent_agent_id === null ? null : HierarchyId::fromStorage($row->parent_agent_id),
                        self::instant($row->effective_from),
                        $row->effective_to === null ? null : self::instant($row->effective_to));
                }
                usort($timeline, static fn (HistoricalParentLink $a, HistoricalParentLink $b): int => $a->from <=> $b->from);
                $selected = null;
                $previous = null;
                foreach ($timeline as $link) {
                    if ($previous !== null && $previous->until != $link->from) {
                        throw new UnexpectedValueException('Gap or overlap in hierarchy history.');
                    }
                    if ($link->contains($at)) {
                        $selected = $link;
                    }
                    $previous = $link;
                }
                if ($previous?->until !== null) {
                    throw new UnexpectedValueException('Hierarchy history lacks a current open interval.');
                }
                if ($selected === null) {
                    if ($chain === []) {
                        return [];
                    }
                    throw new UnexpectedValueException('Ancestor lacks a tenant history link at this instant.');
                }
                $chain[] = $selected;
                $child = $selected->parentId;
            }
            return $chain;
        });
    }

    private static function instant(mixed $value): DateTimeImmutable
    {
        if (!is_string($value) || preg_match('/\A\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d(?:\.\d{1,6})?(?:Z|[+-]\d\d(?::?\d\d)?)\z/', $value) !== 1) {
            throw new UnexpectedValueException('Expected a stored instant with timezone.');
        }
        $time = date_create_immutable($value);
        if ($time === false || DateTimeImmutable::getLastErrors() !== false) {
            throw new UnexpectedValueException('Invalid stored hierarchy instant.');
        }

        return $time;
    }
}
