<?php

declare(strict_types=1);

namespace App\Modules\AgentHierarchy\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use UnexpectedValueException;

/** One history version used by a point-in-time organization view (database/06 §§4,18). */
final readonly class HistoricalParentLink
{
    public function __construct(
        public TenantId $tenant,
        public int $historyId,
        public int $agentId,
        public ?int $parentId,
        public DateTimeImmutable $from,
        public ?DateTimeImmutable $until,
    ) {
        if ($historyId < 1 || $agentId < 1 || ($parentId !== null && ($parentId < 1 || $parentId === $agentId))
            || ($until !== null && $until <= $from)) {
            throw new UnexpectedValueException('Invalid hierarchy history link.');
        }
    }

    public function contains(DateTimeImmutable $instant): bool
    {
        return $this->from <= $instant && ($this->until === null || $instant < $this->until);
    }
}
