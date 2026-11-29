<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use App\Kernel\Errors\ErrorCode;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Foundation\Bootstrap\SetRequestForConsole;
use Illuminate\Http\Request;
use Illuminate\Log\Events\MessageLogged;
use Illuminate\Support\Facades\Artisan;
use Monolog\Handler\BufferHandler;
use Monolog\Level;
use Monolog\LogRecord;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

final class TenantDiagnosticTest extends TestCase
{
    public function test_buffered_plain_records_and_events_keep_their_emitting_tenant_and_request(): void
    {
        $stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $stream);
        $this->app['log']->forgetChannel('stderr');
        $logger = $this->app['log']->channel('stderr');
        $monolog = $logger->getLogger();
        $buffer = new BufferHandler($monolog->popHandler());
        $monolog->pushHandler($buffer);
        $events = [];
        $this->app['events']->listen(MessageLogged::class, static function ($event) use (&$events): void {
            $events[] = $event;
        });
        $context = $this->app->make(TenantContext::class);
        $spoof = ['tenant_id' => 901, 'correlation_id' => 'synthetic-wrong-owner'];
        $logger->withContext($spoof);
        foreach ([31, 47] as $tenant) {
            $context->bind($tenant);
            $this->app->instance('request', Request::create('/local', server: ['HTTP_X_CORRELATION_ID' => 'corr-synthetic-unit-'.$tenant]));
            $logger->warning('discard content', $spoof);
            $context->clear();
        }
        $this->app->forgetInstance('request');
        $logger->notice('no tenant', $spoof);
        $context->bind(59);
        $this->app->instance('request', Request::create('/later', server: ['HTTP_X_CORRELATION_ID' => 'corr-synthetic-unit-59']));
        $buffer->flush();
        rewind($stream);
        $lines = array_map(static fn ($line) => json_decode($line, true, flags: JSON_THROW_ON_ERROR), explode("\n", trim(stream_get_contents($stream))));
        $ids = ['corr-synthetic-unit-31', 'corr-synthetic-unit-47', null];
        self::assertSame($ids, array_column($lines, 'correlation_id'));
        self::assertSame([31, 47, null], array_column($lines, 'tenant_id'));
        self::assertSame(['BOUND', 'BOUND', 'UNAVAILABLE'], array_column(array_column($lines, 'context'), 'tenant_context'));
        self::assertSame($ids, array_column(array_column($events, 'context'), 'correlation_id'));
        self::assertSame([31, 47, null], array_column(array_column($events, 'context'), 'tenant_id'));
        self::assertSame(['diagnostic.redacted', 'diagnostic.redacted', 'diagnostic.redacted'], array_column($events, 'message'));
        $buffer->close();
        fclose($stream);
    }

    public function test_unprojected_monolog_record_ignores_raw_ids_and_the_current_execution(): void
    {
        $stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $stream);
        $this->app['log']->forgetChannel('stderr');
        $monolog = $this->app['log']->channel('stderr')->getLogger();
        $this->app->make(TenantContext::class)->bind(31);
        $this->app->instance('request', Request::create('/late', server: ['HTTP_X_CORRELATION_ID' => 'corr-synthetic-late']));
        $formatter = $monolog->getHandlers()[0]->getFormatter();
        $record = new LogRecord(new \DateTimeImmutable(), 'local', Level::Warning, 'not admitted',
            ['correlation_id' => 'corr-synthetic-spoof', 'tenant_id' => 901]);
        $row = json_decode($formatter->format($record), true, flags: JSON_THROW_ON_ERROR);
        self::assertSame([null, null, 'diagnostic.redacted'], [$row['correlation_id'], $row['tenant_id'], $row['event']]);
        fclose($stream);
    }

    public function test_native_console_command_projections_use_only_the_tenant_of_each_call(): void
    {
        $stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $stream);
        $this->app['log']->forgetChannel('stderr');
        $events = [];
        $this->app['events']->listen(MessageLogged::class, static function ($event) use (&$events): void {
            $events[] = $event;
        });
        (new SetRequestForConsole())->bootstrap($this->app);
        $consoleRequest = $this->app->make('request');
        $tracking = CorrelationId::forRequest($consoleRequest);
        $logger = $this->app['log'];
        $context = $this->app->make(TenantContext::class);
        Artisan::command('test:scoped-log {tenant}', function (string $tenant) use ($context, $logger): void {
            $context->run((int) $tenant, static fn () => $logger->notice('local command'));
        });
        foreach ([31, 47] as $tenant) {
            self::assertSame(0, Artisan::call('test:scoped-log', ['tenant' => $tenant]));
        }
        $logger->notice('after command');
        self::assertSame([31, 47, null], array_column(array_column($events, 'context'), 'tenant_id'));
        self::assertSame(array_fill(0, 3, $tracking->value), array_column(array_column($events, 'context'), 'correlation_id'));
        fclose($stream);
    }

    public static function channels(): iterable
    {
        foreach (['default','emergency','stack','ondemand'] as $channel) { yield $channel => [$channel]; }
    }

    #[DataProvider('channels')]
    public function test_typed_tenant_projection_reaches_sink_and_subscriber_without_ambient_bleed(string $kind): void
    {
        $stream = fopen('php://memory', 'w+'); $events = [];
        $this->app['config']->set('logging.channels.stderr.with.stream', $stream);
        $this->app['config']->set('logging.channels.emergency.path', $stream);
        if ($kind === 'emergency') { $this->app['config']->set('logging.channels.stderr.driver', 'missing-driver'); }
        $manager = $this->app->make('log'); $manager->forgetChannel('stderr');
        $logger = match ($kind) {
            'stack' => $manager->stack(['stderr']),
            'ondemand' => $manager->build(['driver' => 'monolog', 'handler' => \Monolog\Handler\StreamHandler::class, 'with' => ['stream' => $stream], 'level' => 'info']),
            default => $manager->channel('stderr'),
        };
        $this->app['events']->listen(MessageLogged::class, static function ($event) use (&$events): void { $events[] = $event; });
        $context = $this->app->make(TenantContext::class); $id = CorrelationId::mint();
        foreach ([17, 18] as $tenant) {
            $context->bind($tenant);
            $projection = DiagnosticContext::foundationProof($id, $context->current());
            $logger->info('raw secret', ['diagnostic' => $projection, 'tenant_id' => 999, 'raw' => ['account' => 'raw secret']]);
            self::assertSame($projection, $events[array_key_last($events)]->context['diagnostic']);
            self::assertSame('foundation.proof.recorded', $events[array_key_last($events)]->message);
            $context->clear();
        }
        $logger->withContext(['diagnostic' => $projection, 'tenant_id' => 999]);
        $logger->info('raw secret', ['tenant_id' => 999]);
        $context->bind(23);
        $logger->info('health', ['diagnostic' => DiagnosticContext::health($id)]);
        self::assertArrayHasKey('tenant_id', $events[array_key_last($events)]->context);
        self::assertNull($events[array_key_last($events)]->context['tenant_id']);
        $context->clear();
        rewind($stream); $bytes = stream_get_contents($stream); fclose($stream);
        self::assertStringNotContainsString('raw secret', $bytes); self::assertStringNotContainsString('"tenant_id":999', $bytes);
        $rows = array_map(static fn ($line) => json_decode($line, true, flags: JSON_THROW_ON_ERROR), array_values(array_filter(explode("\n", $bytes))));
        $rows = array_slice($rows, -4);
        self::assertSame([17, 18, null, null], array_column($rows, 'tenant_id'));
        self::assertSame(['foundation.proof.recorded','foundation.proof.recorded','diagnostic.redacted','health.query.completed'], array_column($rows, 'event'));
        self::assertSame(['BOUND','BOUND','UNAVAILABLE','UNAVAILABLE'], array_column(array_column($rows,'context'),'tenant_context'));
        self::assertSame([$id->value, $id->value], array_slice(array_column($rows,'correlation_id'),0,2));
    }
}
