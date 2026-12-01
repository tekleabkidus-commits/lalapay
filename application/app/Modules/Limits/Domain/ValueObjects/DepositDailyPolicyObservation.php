<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use InvalidArgumentException;

/** Resolves scope-verified observations. The caller owns physical history and its read evidence. */
final readonly class DepositDailyPolicyObservation
{
    private function __construct(
        public ?HistoricalDepositDailyLimit $effective,
        public ?DepositDailyLimitSource $unavailableAt,
    ) {}

    /**
     * A dated observation with null bound witnesses absence for the bound scope.
     * An omitted cell precludes fallback past that precedence level.
     *
     * @param array<string, HistoricalDepositDailyLimit> $observed keyed by source enum case name
     */
    public static function resolve(TenantId $binding, int $agentId, int $tenantMethodId, DateTimeImmutable $at, array $observed): self
    {
        if ($agentId < 1 || $tenantMethodId < 1) {
            throw new InvalidArgumentException('Incomplete deposit limit decision scope.');
        }
        foreach (DepositDailyLimitSource::cases() as $source) {
            if (!array_key_exists($source->name, $observed)) {
                return new self(null, $source);
            }
            $candidate = $observed[$source->name];
            if ($candidate->source !== $source || !$candidate->covers($binding, $agentId, $tenantMethodId, $at)) {
                return new self(null, $source);
            }
            if ($candidate->bound === null) {
                continue;
            }
            if (!$candidate->bound->currency()->isEnabled() || $candidate->bound->toMinor() < 0) {
                return new self(null, $source);
            }
            return new self($candidate, null);
        }

        return new self(null, null);
    }
}
