<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use App\Kernel\Errors\ErrorCode;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Log\Events\MessageLogged;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

final class TenantDiagnosticTest extends TestCase
{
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
        $logger->info('health', ['diagnostic' => DiagnosticContext::health($id)]);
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
