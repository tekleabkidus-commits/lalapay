<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Identity\Domain\ValueObjects\SessionBinding;
use App\Modules\Identity\Domain\ValueObjects\SessionObservation;
use App\Modules\Identity\Domain\ValueObjects\StepUpObservation;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use DateTimeImmutable;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;

final class SessionEvidenceTest extends TestCase
{
    public function test_only_exact_active_server_session_matches_in_each_realm(): void
    {
        $now = new DateTimeImmutable('2026-11-01T06:00:00Z');
        $tenant = TenantId::fromInt(1);
        $staff = new SessionBinding(UserRealm::Tenant, $tenant, 1, 'ref1');
        $agent = new SessionBinding(UserRealm::Agent, $tenant, 1, 'ref1');
        $saas = new SessionBinding(UserRealm::Saas, null, 1, 'ref1');
        $created = $now->modify('-2 hours');
        $expires = $now->modify('+1 hour');
        foreach ([$staff, $agent, $saas] as $binding) {
            $session = new SessionObservation($binding, $created, $created, $expires, $expires, null);
            foreach ([$staff, $agent, $saas] as $candidate) {
                self::assertSame($binding === $candidate, $session->matchesAt($candidate, $now));
            }
        }
        $current = new SessionObservation($staff, $created, $created, $expires, $expires, null);
        foreach ([
            new SessionBinding(UserRealm::Tenant, TenantId::fromInt(2), 1, 'ref1'),
            new SessionBinding(UserRealm::Tenant, $tenant, 2, 'ref1'),
            new SessionBinding(UserRealm::Tenant, $tenant, 1, 'ref2'),
        ] as $other) {
            self::assertFalse($current->matchesAt($other, $now));
        }
        foreach ([
            [$created, $created, $now, $expires, null],
            [$created, $created, $expires, $now, null],
            [$created, $created, $expires, $expires, $now],
            [$created, $expires, $expires, $expires, null],
            [$now, $created, $expires, $expires, null],
        ] as $times) {
            self::assertFalse((new SessionObservation($staff, ...$times))->matchesAt($staff, $now));
        }
    }

    public function test_saas_realm_cannot_acquire_tenant_scope_by_session_binding(): void
    {
        $this->expectException(InvalidArgumentException::class);
        new SessionBinding(UserRealm::Saas, TenantId::fromInt(1), 1, 'ref');
    }

    public function test_step_up_requires_current_session_success_action_and_configured_elapsed_time(): void
    {
        $now = (new DateTimeImmutable('2026-11-01T06:01:00.123456Z'))->setTimezone(new \DateTimeZone('America/New_York'));
        $clock = $this->createStub(Clock::class);
        $clock->method('now')->willReturn($now);
        $tenant = TenantId::fromInt(7);
        $binding = new SessionBinding(UserRealm::Tenant, $tenant, 9, 'session-1');
        $other = new SessionBinding(UserRealm::Tenant, $tenant, 10, 'session-1');
        $created = new DateTimeImmutable('2026-11-01T02:00:00Z');
        $expires = new DateTimeImmutable('2026-11-01T08:00:00Z');
        $session = new SessionObservation($binding, $created, $created, $expires, $expires, null);
        $atEdge = new DateTimeImmutable('2026-11-01T05:56:00.123456Z');
        $justFresh = $atEdge->modify('+1 microsecond');
        $event = new StepUpObservation(8, $binding, 'TRANSFER_CORRECTION', true, $justFresh);
        self::assertTrue($event->freshFor($binding, $session, 'TRANSFER_CORRECTION', 300, $clock));
        self::assertFalse($event->freshFor($other, $session, 'TRANSFER_CORRECTION', 300, $clock));
        self::assertFalse($event->freshFor($binding, null, 'TRANSFER_CORRECTION', 300, $clock));
        self::assertFalse($event->freshFor($binding, $session, 'STATEMENT_CORRECTION', 300, $clock));
        self::assertFalse($event->freshFor($binding, $session, 'TRANSFER_CORRECTION', 0, $clock));
        $revoked = new SessionObservation($binding, $created, $created, $expires, $expires, $now);
        self::assertFalse($event->freshFor($binding, $revoked, 'TRANSFER_CORRECTION', 300, $clock));
        foreach ([
            [$binding, true, $atEdge],
            [$binding, false, $justFresh],
            [$binding, true, $now->modify('+1 microsecond')],
            [$other, true, $justFresh],
        ] as [$subject, $succeeded, $verified]) {
            self::assertFalse((new StepUpObservation(9, $subject, 'TRANSFER_CORRECTION', $succeeded, $verified))
                ->freshFor($binding, $session, 'TRANSFER_CORRECTION', 300, $clock));
        }
        $rotated = new SessionObservation($binding, $now, $now, $expires, $expires, null);
        self::assertFalse($event->freshFor($binding, $rotated, 'TRANSFER_CORRECTION', 300, $clock));
    }
}
