<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use InvalidArgumentException;

/** Dated value or positively witnessed absence for one decision scope. */
final readonly class HistoricalDepositDailyLimit
{
    public function __construct(
        public TenantId $binding,
        public int $agentId,
        public int $tenantMethodId,
        public DepositDailyLimitSource $source,
        public string $version,
        public DateTimeImmutable $effectiveFrom,
        public ?DateTimeImmutable $effectiveTo,
        public ?Money $bound,
    ) {
        if ($agentId < 1 || $tenantMethodId < 1 || trim($version) === ''
            || ($effectiveTo !== null && $effectiveTo <= $effectiveFrom)) {
            throw new InvalidArgumentException('Invalid historical deposit limit observation.');
        }
    }

    public function covers(TenantId $binding, int $agentId, int $tenantMethodId, DateTimeImmutable $at): bool
    {
        return $this->binding === $binding && $this->agentId === $agentId && $this->tenantMethodId === $tenantMethodId
            && $at >= $this->effectiveFrom && ($this->effectiveTo === null || $at < $this->effectiveTo);
    }
}
