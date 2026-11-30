<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Support\InternalAccess;
use Illuminate\Contracts\Foundation\MaintenanceMode;
use Illuminate\Log\Events\MessageLogged;
use Illuminate\Support\Facades\Gate;
use Monolog\Handler\AbstractProcessingHandler;
use Monolog\LogRecord;
use PHPUnit\Framework\Attributes\DataProvider;
use RuntimeException;
use Tests\TestCase;

final class HealthResponseMetricTest extends TestCase
{
    public function test_health_reads_emit_one_bounded_counter_delta_for_each_kernel_response(): void
    {
        $stream = $this->captureLogs();

        $marker = 'synthetic-private-metric-value';
        $this->withHeaders(['Authorization' => 'Bearer '.$marker, 'X-Correlation-Id' => 'correlation-health-denied'])
            ->getJson('/internal/health?unexpected='.$marker)->assertForbidden()->assertJsonMissingPath('metric');
        $this->head('/internal/health', ['X-Correlation-Id' => 'correlation-health-head'])->assertForbidden();
        $this->getJson('/internal/health/other')->assertNotFound();
        $this->postJson('/internal/health', ['probe' => $marker]);

        // Only this fixture bypasses the unavailable network/ops adapter.
        $this->withoutMiddleware(InternalAccess::class);
        Gate::swap(new \Illuminate\Auth\Access\Gate($this->app, static fn (): null => null));
        Gate::define('view-system-health', static fn (?object $user = null): bool => true);
        $this->withHeader('X-Correlation-Id', 'correlation-health-allowed')->getJson('/internal/health?probe=boot')
            ->assertOk()->assertJsonPath('status', 'booted')->assertJsonMissingPath('metric');
        $this->withHeader('X-Correlation-Id', 'correlation-health-invalid')->getJson('/internal/health?probe='.$marker)
            ->assertUnprocessable();

        $this->enterMaintenance();
        $this->withHeader('X-Correlation-Id', 'correlation-health-maintenance')->getJson('/internal/health')->assertServiceUnavailable();

        rewind($stream);
        $output = stream_get_contents($stream);
        fclose($stream);
        self::assertStringNotContainsString($marker, $output);
        $metrics = [];
        foreach (explode("\n", trim($output)) as $line) {
            $record = json_decode($line, true, flags: JSON_THROW_ON_ERROR);
            if ($record['event'] !== 'health.http.response') {
                self::assertArrayNotHasKey('metric', $record['context']);
                continue;
            }
            self::assertNull($record['tenant_id']);
            self::assertSame('SystemHealth', $record['module']);
            $metrics[] = [$record['correlation_id'], $record['context']['metric']];
        }

        $outcomes = [
            'correlation-health-denied' => '4xx',
            'correlation-health-head' => '4xx',
            'correlation-health-allowed' => '2xx',
            'correlation-health-invalid' => '4xx',
            'correlation-health-maintenance' => '5xx',
        ];
        $expected = [];
        foreach ($outcomes as $correlation => $outcome) {
            $expected[] = [$correlation, [
                'name' => 'platform_system_health_responses_total', 'type' => 'counter', 'delta' => 1,
                'labels' => ['module' => 'SystemHealth', 'outcome' => $outcome],
            ]];
        }
        self::assertSame($expected, $metrics);
    }

    public static function telemetryFailures(): iterable
    {
        yield 'sink fails before write' => [false, 0];
        yield 'subscriber fails after write' => [true, 2];
    }

    #[DataProvider('telemetryFailures')]
    public function test_observation_failure_preserves_the_handled_response(bool $failAfterWrite, int $written): void
    {
        $stream = $this->captureLogs();
        if ($failAfterWrite) {
            $this->app['events']->listen(MessageLogged::class, static function (MessageLogged $event): void {
                if ($event->message === 'health.http.response') {
                    throw new RuntimeException('Synthetic private telemetry failure');
                }
            });
        } else {
            $logger = $this->app->make('log')->channel('stderr')->getLogger();
            $logger->pushHandler(new class extends AbstractProcessingHandler {
                protected function write(LogRecord $record): void
                {
                    if ($record->message === 'health.http.response') {
                        throw new RuntimeException('Synthetic private telemetry failure');
                    }
                }
            });
        }

        $this->getJson('/internal/health')->assertForbidden()->assertJsonPath('code', 'FORBIDDEN');
        $this->enterMaintenance();
        $response = $this->getJson('/internal/health')->assertServiceUnavailable()->assertJsonPath('code', 'SERVICE_UNAVAILABLE');
        self::assertStringNotContainsString('Synthetic private telemetry failure', $response->getContent());

        rewind($stream);
        $output = stream_get_contents($stream);
        fclose($stream);
        self::assertSame($written, substr_count($output, 'platform_system_health_responses_total'));
        self::assertStringNotContainsString('Synthetic private telemetry failure', $output);
    }

    /** @return resource */
    private function captureLogs()
    {
        $stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $stream);
        $this->app->make('log')->forgetChannel('stderr');
        return $stream;
    }

    private function enterMaintenance(): void
    {
        $maintenance = $this->createStub(MaintenanceMode::class);
        $maintenance->method('active')->willReturn(true);
        $maintenance->method('data')->willReturn([]);
        $this->app->instance(MaintenanceMode::class, $maintenance);
    }
}
