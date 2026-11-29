<?php

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Correlation\RequestCorrelationScope;
use Illuminate\Contracts\Http\Kernel;
use Illuminate\Http\Request;
use Illuminate\Log\Events\MessageLogged;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

final class EarlyCorrelationReviewTest extends TestCase
{
    public static function inputs(): array
    {
        return [
            'new edge' => [null],
            'unusable single header' => ['short'],
            'two input values' => [['ordinary-tracking-first', 'ordinary-tracking-second']],
            'accepted edge' => ['ordinary-tracking-first'],
        ];
    }

    #[DataProvider('inputs')]
    public function test_tracking_in_an_early_retained_copy_and_again_on_a_separate_edge(string|array|null $incoming): void
    {
        $kernel = $this->app->make(Kernel::class);
        $logger = $this->app['log'];
        $seen = [];
        $retained = null;
        $this->app['events']->listen(MessageLogged::class, static function ($event) use (&$seen) {
            $seen[] = $event->context['correlation_id'];
        });
        $kernel->prependMiddleware(function ($request, $next) use ($logger, &$retained) {
            $retained = $request->duplicate()->duplicate();
            $this->app->instance('request', $retained);
            $logger->notice('inspect early request');
            $this->app->instance('request', $request);
            return $next($request);
        });
        $original = Request::create('/missing-local-route');
        if ($incoming !== null) { $original->headers->set('X-Correlation-Id', $incoming); }
        $response = $kernel->handle($original);
        $id = $response->headers->get('X-Correlation-Id');
        self::assertTrue(CorrelationId::accepts($id));
        self::assertSame($id, $seen[0]);
        if ($incoming === 'ordinary-tracking-first') { self::assertSame($incoming, $id); }
        $kernel->terminate($original, $response);
        $previous = $retained;
        $this->app->instance('request', $previous);
        self::assertNull(RequestCorrelationScope::current($this->app));
        $previous->headers->set('X-Correlation-Id', 'independent-second-edge');
        $again = $kernel->handle($previous);
        self::assertSame('independent-second-edge', $again->headers->get('X-Correlation-Id'));
        $kernel->terminate($previous, $again);
        $this->app->instance('request', $original);
        self::assertNull(RequestCorrelationScope::current($this->app));
    }
}
