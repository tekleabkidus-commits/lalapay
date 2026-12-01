<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Limits\Domain\ValueObjects\DepositDailyLimitSource as Source;
use App\Modules\Limits\Domain\ValueObjects\DepositDailyPolicyObservation;
use App\Modules\Limits\Domain\ValueObjects\HistoricalDepositDailyLimit;
use DateTimeImmutable;
use PHPUnit\Framework\TestCase;

final class HistoricalDepositDailyPolicyTest extends TestCase
{
    public function test_all_six_precedence_paths_preserve_exact_bound_and_historical_version(): void
    {
        $tenant = TenantId::fromInt(1);
        $at = new DateTimeImmutable('2026-12-01T00:00:00Z');
        $expectedOrder = [Source::AgentMethod, Source::Agent, Source::TenantMethod, Source::Tenant, Source::SaasMethod, Source::Saas];
        $cells = [];
        foreach ($expectedOrder as $index => $source) {
            $cells[$source->name] = new HistoricalDepositDailyLimit(
                $tenant, 2, 3, $source, 'candidate-'.$index, $at, $at->modify('+1 second'), Money::ofMinor($index, Currency::ETB),
            );
        }
        foreach ($expectedOrder as $index => $source) {
            $result = DepositDailyPolicyObservation::resolve($tenant, 2, 3, $at, $cells);
            self::assertSame($cells[$source->name], $result->effective);
            self::assertSame($index, $result->effective?->bound?->toMinor());
            self::assertNull($result->unavailableAt);
            $cells[$source->name] = new HistoricalDepositDailyLimit(
                $tenant, 2, 3, $source, 'known-absent-'.$index, $at, null, null,
            );
        }
        $none = DepositDailyPolicyObservation::resolve($tenant, 2, 3, $at, $cells);
        self::assertNull($none->effective);
        self::assertNull($none->unavailableAt);
    }

    public function test_unknown_or_expired_higher_evidence_never_falls_to_the_lower_policy(): void
    {
        $tenant = TenantId::fromInt(1);
        $at = new DateTimeImmutable('2026-12-01T00:00:00Z');
        $lower = new HistoricalDepositDailyLimit(
            $tenant, 2, 3, Source::Agent, 'valid', $at, null, Money::of('0.01', Currency::ETB),
        );
        $expired = new HistoricalDepositDailyLimit(
            $tenant, 2, 3, Source::AgentMethod, 'expired', $at->modify('-1 minute'), $at, Money::of('100.00', Currency::ETB),
        );
        $foreign = new HistoricalDepositDailyLimit(
            TenantId::fromInt(1), 2, 3, Source::AgentMethod, 'wrong-binding', $at, null, Money::of('0.01', Currency::ETB),
        );
        foreach ([['Agent' => $lower], ['AgentMethod' => $expired, 'Agent' => $lower], ['AgentMethod' => $foreign, 'Agent' => $lower]] as $cells) {
            $result = DepositDailyPolicyObservation::resolve($tenant, 2, 3, $at, $cells);
            self::assertNull($result->effective);
            self::assertSame(Source::AgentMethod, $result->unavailableAt);
        }
        $absence = new HistoricalDepositDailyLimit(
            $tenant, 2, 3, Source::AgentMethod, 'absence', $at, $at->modify('+1 minute'), null,
        );
        $observed = ['AgentMethod' => $absence, 'Agent' => $lower];
        self::assertSame($lower, DepositDailyPolicyObservation::resolve($tenant, 2, 3, $at, $observed)->effective);
        foreach ([
            [TenantId::fromInt(1), 2, 3, $at],
            [$tenant, 2, 4, $at],
            [$tenant, 5, 3, $at],
            [$tenant, 2, 3, $at->modify('+1 minute')],
        ] as [$binding, $agent, $method, $when]) {
            $invalid = DepositDailyPolicyObservation::resolve($binding, $agent, $method, $when, $observed);
            self::assertNull($invalid->effective);
            self::assertSame(Source::AgentMethod, $invalid->unavailableAt);
        }
    }
}
