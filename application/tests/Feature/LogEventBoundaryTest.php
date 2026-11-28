<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use Illuminate\Http\Request;
use Illuminate\Log\Events\MessageLogged;
use Illuminate\Support\Facades\Context;
use PHPUnit\Framework\Attributes\DataProvider;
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
