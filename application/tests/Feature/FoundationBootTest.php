<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Clock\Clock;
use App\Kernel\Correlation\CorrelationId;
use App\Modules\SystemHealth\Application\Handlers\HealthQueryHandler;
use App\Modules\SystemHealth\Application\Queries\HealthQuery;
use Tests\TestCase;

final class FoundationBootTest extends TestCase
{
    public function test_E002_AC05_health_query_resolves_lower_clock_contract(): void
    {
        $this->assertInstanceOf(Clock::class, $this->app->make(Clock::class));
        $summary = $this->app->make(HealthQueryHandler::class)->handle(new HealthQuery(CorrelationId::mint()));
        $this->assertSame('booted', $summary->status);
        $this->assertStringEndsWith('+00:00', $summary->observedAt);
    }

    public function test_health_observation_serializes_the_supplied_instant_in_utc(): void
    {
        $clock = $this->createStub(Clock::class);
        $clock->method('now')->willReturn(new \DateTimeImmutable('2026-11-30T01:15:20+03:00'));
        $this->app->instance(Clock::class, $clock);

        $summary = $this->app->make(HealthQueryHandler::class)->handle(new HealthQuery(CorrelationId::mint()));

        self::assertSame('2026-11-29T22:15:20+00:00', $summary->toResponseData()['observed_at']);
    }

    public function test_internal_health_denies_access_before_ops_credentials_exist(): void
    {
        $this->getJson('/internal/health')->assertForbidden();
    }

    public function test_framework_does_not_register_public_storage_upload_or_download_routes(): void
    {
        $this->getJson('/storage/private-file')->assertNotFound();
        $this->putJson('/storage/private-file', ['data'=>'probe'])->assertNotFound();
        $routes = $this->app->make('router')->getRoutes();
        foreach ($routes as $route) {
            $this->assertStringStartsWith('internal/', $route->uri());
        }
    }
}
