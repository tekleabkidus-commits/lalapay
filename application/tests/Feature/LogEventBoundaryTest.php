<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use Illuminate\Contracts\Debug\ExceptionHandler;
use Illuminate\Contracts\Http\Kernel;
use Illuminate\Foundation\Events\Terminating;
use Illuminate\Foundation\Http\Events\RequestHandled;
use Illuminate\Http\Request;
use Illuminate\Log\Events\MessageLogged;
use Illuminate\Support\Facades\Context;
use PHPUnit\Framework\Attributes\DataProvider;
use Symfony\Component\Process\Process;
use Tests\TestCase;

final class LogEventBoundaryTest extends TestCase
{
    private const RAW = 'SYNTHETIC_logevent_AUTH_account_12345678_SELECT_private';
    /** @var resource */
    private $stream;

    protected function setUp(): void
    {
        parent::setUp();
        $this->stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $this->stream);
        $this->app['config']->set('logging.channels.emergency.path', $this->stream);
        $this->app->make('log')->forgetChannel('stderr');
    }

    protected function tearDown(): void
    {
        parent::tearDown();
        if (is_resource($this->stream)) { fclose($this->stream); }
    }

    public static function channels(): iterable
    {
        foreach (['default', 'emergency', 'stack', 'ondemand'] as $channel) { yield $channel => [$channel]; }
    }

    #[DataProvider('channels')]
    public function test_events_and_actual_sink_receive_only_safe_per_call_projection(string $kind): void
    {
        $events = [];
        $this->app['events']->listen(MessageLogged::class, static function (MessageLogged $event) use (&$events): void {
            $events[] = ['level' => $event->level, 'message' => $event->message, 'context' => $event->context];
        });
        $this->app->make('log')->shareContext(['Authorization' => self::RAW,
            'diagnostic' => DiagnosticContext::health(CorrelationId::mint())]);
        Context::add('ambient-account', self::RAW);
        if ($kind === 'emergency') {
            $this->app['config']->set('logging.channels.stderr.driver', 'missing-driver');
        }
        $manager = $this->app->make('log');
        $logger = match ($kind) {
            'stack' => $manager->stack(['stderr']),
            'ondemand' => $manager->build(['driver' => 'monolog', 'handler' => \Monolog\Handler\StreamHandler::class,
                'with' => ['stream' => $this->stream], 'level' => 'info']),
            default => $manager->channel('stderr'),
        };
        $logger->withContext(['session-token' => self::RAW]);
        $hooks = 0;
        $value = new class($hooks) implements \Stringable, \JsonSerializable {
            public function __construct(private int &$hooks) {}
            public function __toString(): string { ++$this->hooks; throw new \LogicException('Original message conversion is forbidden'); }
            public function jsonSerialize(): mixed { ++$this->hooks; throw new \LogicException('Original context serialization is forbidden'); }
        };
        $logger->warning($value, [self::RAW => ['Authorization' => self::RAW, 'account' => self::RAW, 'object' => $value],
            'exception' => new \RuntimeException(self::RAW)]);
        $id = CorrelationId::mint();
        $diagnostic = DiagnosticContext::health($id);
        $logger->info(self::RAW, ['diagnostic' => $diagnostic, 'nested' => ['account' => self::RAW]]);
        self::assertSame(0, $hooks);
        self::assertGreaterThanOrEqual(2, count($events));
        foreach ($events as $event) {
            self::assertStringNotContainsString(self::RAW, json_encode($event, JSON_THROW_ON_ERROR));
            self::assertContains($event['message'], ['diagnostic.redacted', 'health.query.completed']);
            self::assertArrayNotHasKey('Authorization', $event['context']);
        }
        $last = $events[array_key_last($events)];
        self::assertSame($diagnostic, $last['context']['diagnostic']);
        self::assertSame($id->value, $last['context']['correlation_id']);
        self::assertSame('health.query.completed', $last['message']);
        rewind($this->stream);
        $text = stream_get_contents($this->stream);
        self::assertStringNotContainsString(self::RAW, $text);
        $lines = array_map(static fn (string $line): array => json_decode($line, true, flags: JSON_THROW_ON_ERROR), explode("\n", trim($text)));
        self::assertSame('health.query.completed', $lines[array_key_last($lines)]['event']);
        self::assertSame($id->value, $lines[array_key_last($lines)]['correlation_id']);
        self::assertSame('diagnostic.redacted', $lines[count($lines) - 2]['event']);
    }

    public function test_request_correlation_ends_after_termination_for_plain_logs_and_error_reports(): void
    {
        $kernel = $this->app->make(Kernel::class);
        $logger = $this->app->make('log');
        $events = [];
        $this->app['events']->listen(MessageLogged::class, static function (MessageLogged $event) use (&$events): void {
            $events[] = $event->context['correlation_id'];
        });
        // Both callbacks are inside the HTTP execution.
        $this->app['events']->listen(RequestHandled::class, static fn () => $logger->info('handled'));
        $this->app['events']->listen(Terminating::class, static fn () => $logger->info('terminating'));
        $explicit = DiagnosticContext::health(CorrelationId::mint());
        foreach (['corr-lifetime-request-A', 'corr-lifetime-request-B'] as $incoming) {
            $request = Request::create('/absent', server: ['HTTP_X_CORRELATION_ID' => $incoming]);
            $response = $kernel->handle($request);
            self::assertSame($incoming, $response->headers->get('X-Correlation-Id'));
            $logger->info('explicit', ['diagnostic' => $explicit]);
            $kernel->terminate($request, $response);
            self::assertSame($request, $this->app->make('request'));

            $logger->info('separate operation');
            $this->app->make(ExceptionHandler::class)->report(new \RuntimeException('separate error'));
            $reportId = end($events);
            self::assertNotSame($incoming, $reportId);
            self::assertTrue(CorrelationId::accepts($reportId));
            self::assertSame([$incoming, $explicit->correlationId->value, $incoming, null, $reportId],
                array_slice($events, -5));

            rewind($this->stream);
            $records = array_map(static fn ($line) => json_decode($line, true, flags: JSON_THROW_ON_ERROR),
                explode("\n", trim(stream_get_contents($this->stream))));
            self::assertSame($events, array_column($records, 'correlation_id'));
        }
    }

    public static function correlationHeaders(): iterable
    {
        yield 'missing' => [null];
        yield 'invalid' => ['short'];
        yield 'accepted' => ['corr-early-copy-fixture'];
    }

    #[DataProvider('correlationHeaders')]
    public function test_early_request_copy_and_problem_response_share_the_edge_correlation(?string $incoming): void
    {
        $request = Request::create('/absent');
        if ($incoming !== null) {
            $request->headers->set('X-Correlation-Id', $incoming);
        }
        $earlyId = null;
        $this->app->rebinding('request', static function ($app, Request $bound) use ($request, &$earlyId): void {
            if ($bound === $request) {
                $earlyId ??= CorrelationId::forRequest($bound->duplicate())->value;
            }
        });
        $kernel = $this->app->make(Kernel::class);
        $response = $kernel->handle($request);
        $kernel->terminate($request, $response);

        $edgeId = $response->headers->get('X-Correlation-Id');
        self::assertTrue(CorrelationId::accepts($edgeId));
        self::assertSame($edgeId, $earlyId);
        self::assertSame($edgeId, $response->getData(true)['correlation_id']);
        rewind($this->stream);
        $diagnostic = json_decode(trim(stream_get_contents($this->stream)), true, flags: JSON_THROW_ON_ERROR);
        self::assertSame($edgeId, $diagnostic['correlation_id']);
        if ($incoming !== null && CorrelationId::accepts($incoming)) {
            self::assertSame($incoming, $edgeId);
        }
    }

    public function test_bound_request_copy_finishes_with_its_owner_and_can_start_another_execution(): void
    {
        $ids = [];
        $this->app['events']->listen(MessageLogged::class, static function ($event) use (&$ids): void {
            $ids[] = $event->context['correlation_id'];
        });
        $this->app['events']->listen(RequestHandled::class, function (RequestHandled $event): void {
            $this->app->instance('request', $event->request->duplicate());
        });
        $kernel = $this->app->make(Kernel::class);
        $first = Request::create('/absent', server: ['HTTP_X_CORRELATION_ID' => 'corr-first-execution']);
        $response = $kernel->handle($first);
        $copy = $this->app->make('request');
        self::assertNotSame($first, $copy);
        $kernel->terminate($first, $response);
        $this->app->make('log')->info('between executions');
        self::assertNull(end($ids));
        $copy->headers->set('X-Correlation-Id', 'corr-second-execution');
        $next = $kernel->handle($copy);
        self::assertSame('corr-second-execution', $next->headers->get('X-Correlation-Id'));
        $kernel->terminate($copy, $next);
    }

    public function test_public_entry_releases_correlation_when_sending_the_response_throws(): void
    {
        $process = new Process([PHP_BINARY, '-r', <<<'ENTRY'
            $_SERVER['REQUEST_URI'] = '/absent';
            $_SERVER['REQUEST_METHOD'] = 'GET';
            $_SERVER['HTTP_X_CORRELATION_ID'] = 'corr-synthetic-send-issue';
            $failure = new RuntimeException('Fixture send failure.');
            ob_start(static function () use ($failure) { throw $failure; }, 1);
            try {
                require 'public/index.php';
                exit(1);
            } catch (RuntimeException $caught) {
                if ($caught !== $failure) { throw $caught; }
            }
            $app['log']->info('after send failure');
            ENTRY], dirname(__DIR__, 2), ['APP_ENV' => 'ci']);
        $process->mustRun();
        $records = array_map(static fn ($line) => json_decode($line, true, flags: JSON_THROW_ON_ERROR),
            explode("\n", trim($process->getErrorOutput())));
        self::assertSame(['corr-synthetic-send-issue', null], array_column($records, 'correlation_id'));
    }

    public static function escapingLifecycleEvents(): iterable
    {
        yield 'handle escapes without a response' => [RequestHandled::class];
        yield 'termination listener escapes' => [Terminating::class];
    }

    #[DataProvider('escapingLifecycleEvents')]
    public function test_failed_lifecycle_callbacks_end_request_correlation(string $event): void
    {
        $logger = $this->app->make('log');
        $ids = [];
        $this->app['events']->listen(MessageLogged::class, static function ($event) use (&$ids): void {
            $ids[] = $event->context['correlation_id'];
        });
        $failure = new \RuntimeException('synthetic lifecycle failure');
        $this->app['events']->listen($event, static function () use ($failure, $logger): never {
            $logger->info('inside callback');
            throw $failure;
        });
        $kernel = $this->app->make(Kernel::class);
        $request = Request::create('/absent', server: ['HTTP_X_CORRELATION_ID' => 'corr-lifetime-escaped']);
        try {
            $response = $kernel->handle($request);
            $kernel->terminate($request, $response);
            self::fail('Expected lifecycle exception.');
        } catch (\RuntimeException $caught) {
            self::assertSame($failure, $caught);
        }
        $logger->info('after callback');
        self::assertSame(['corr-lifetime-escaped', null], array_slice($ids, -2));
    }

    public function test_unstructured_log_event_correlation_is_current_request_and_not_shared_context(): void
    {
        $events = [];
        $this->app['events']->listen(MessageLogged::class, static function (MessageLogged $event) use (&$events): void { $events[] = $event; });
        $logger = $this->app->make('log');
        $logger->shareContext(['diagnostic' => DiagnosticContext::health(CorrelationId::mint())]);
        foreach (['corr-synthetic-request-A', 'corr-synthetic-request-B'] as $incoming) {
            $request = Request::create('/test', server: ['HTTP_X_CORRELATION_ID' => $incoming]);
            $this->app->instance('request', $request);
            $logger->warning(self::RAW, ['correlation_id' => self::RAW]);
            self::assertSame($incoming, $events[array_key_last($events)]->context['correlation_id']);
            self::assertSame('diagnostic.redacted', $events[array_key_last($events)]->message);
        }
    }
}
