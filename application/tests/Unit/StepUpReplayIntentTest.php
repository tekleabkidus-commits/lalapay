<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Identity\Domain\ValueObjects\SessionBinding;
use App\Modules\Identity\Domain\ValueObjects\SessionObservation;
use App\Modules\Identity\Domain\ValueObjects\StepUpObservation;
use App\Modules\Identity\Domain\ValueObjects\StepUpReplayIntent;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use DateTimeImmutable;
use PHPUnit\Framework\TestCase;

final class StepUpReplayIntentTest extends TestCase
{
    public function test_retry_binds_the_exact_original_intent_and_rechecks_current_session(): void
    {
        $now = new DateTimeImmutable('2025-01-05T12:00:00Z');
        $clock = $this->createStub(Clock::class);
        $clock->method('now')->willReturn($now);
        $binding = new SessionBinding(UserRealm::Tenant, TenantId::fromInt(7), 11, 'session-ref');
        $created = $now->modify('-1 hour');
        $expires = $now->modify('+1 hour');
        $session = new SessionObservation($binding, $created, $created, $expires, $expires, null);
        $mfa = new StepUpObservation(9, $binding, 'ledger.adjust', true, $now->modify('-1 minute'));
        $original = new StepUpReplayIntent($binding, 'ledger.adjust', 'opaque-key', 'accepted-hash');
        $retry = new StepUpReplayIntent($binding, 'ledger.adjust', 'opaque-key', 'accepted-hash');
        self::assertTrue($original->matchesFreshRetry($retry, $mfa, $session, 300, $clock));
        foreach ([
            [$binding, 'ledger.reverse', 'opaque-key', 'accepted-hash'],
            [$binding, 'ledger.adjust', 'opaque-key ', 'accepted-hash'],
            [$binding, 'ledger.adjust', 'opaque-key', 'different-hash'],
            [new SessionBinding(UserRealm::Agent, TenantId::fromInt(7), 11, 'session-ref'), 'ledger.adjust', 'opaque-key', 'accepted-hash'],
        ] as $changed) {
            self::assertFalse($original->matchesFreshRetry(new StepUpReplayIntent(...$changed), $mfa, $session, 300, $clock));
        }
        self::assertFalse($original->matchesFreshRetry($retry, null, $session, 300, $clock));
        self::assertFalse($original->matchesFreshRetry($retry, $mfa, null, 300, $clock));
        self::assertFalse($original->matchesFreshRetry($retry, $mfa, $session, 60, $clock));
    }

    public function test_opaque_key_length_boundary_preserves_all_128_bytes(): void
    {
        $binding = new SessionBinding(UserRealm::Tenant, TenantId::fromInt(7), 11, 'session-ref');
        $key = str_repeat('A', 127) . ' ';
        self::assertInstanceOf(StepUpReplayIntent::class, new StepUpReplayIntent($binding, 'action', $key, 'hash'));
        $this->expectException(\InvalidArgumentException::class);
        new StepUpReplayIntent($binding, 'action', $key . 'B', 'hash');
    }
}
