<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Http\RequestTenantScope;
use App\Kernel\Http\ResponseData;
use App\Kernel\Http\SuccessResponse;
use App\Kernel\Http\TenantHttpKernel;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Contracts\Http\Kernel;
use Illuminate\Foundation\Events\Terminating;
use Illuminate\Foundation\Http\Events\RequestHandled;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\TestCase;

final class TenantHttpLifetimeTest extends TestCase
{
    public function test_request_context_survives_diagnostics_and_termination_then_clears_on_reuse(): void
    {
        $context = $this->app->make(TenantContext::class);
        $kernel = $this->app->make(Kernel::class);
        $observed = [];
        foreach ([RequestHandled::class, Terminating::class] as $event) {
            $this->app['events']->listen($event, static function () use ($context, &$observed, $event): void {
                $observed[] = [$event, $context->current()->value];
            });
        }
        $stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $stream);
        $this->app->make('log')->forgetChannel('stderr');
        try {
            foreach ([['completed', 17, 200], ['failed', 18, 503]] as [$name, $tenant, $status]) {
                $path = '/__test/lifetime/'.$name;
                Route::get($path, static function () use ($tenant, $context, $status): SuccessResponse {
                    self::assertNull($context->currentOrNull());
                    $context->bind($tenant);
                    if ($status === 503) { abort(503); }
                    return new SuccessResponse(new class implements ResponseData {
                        public function toResponseData(): array { return ['completed' => true]; }
                    });
                });
                $request = Request::create($path, server: ['HTTP_X_CORRELATION_ID' => 'corr-request-fixture-01']);
                $response = $kernel->handle($request);
                self::assertSame($status, $response->getStatusCode());
                $kernel->terminate($request, $response);
                self::assertNull($context->currentOrNull());
            }
            self::assertSame([[RequestHandled::class, 17], [Terminating::class, 17],
                [RequestHandled::class, 18], [Terminating::class, 18]], $observed);
            rewind($stream);
            $row = json_decode(trim(stream_get_contents($stream)), true, flags: JSON_THROW_ON_ERROR);
            self::assertSame(18, $row['tenant_id']);
            self::assertSame('corr-request-fixture-01', $row['correlation_id']);
        } finally { fclose($stream); }
    }

    public function test_scoped_container_reset_during_request_preserves_its_owner_until_release(): void
    {
        $kernel = $this->app->make(Kernel::class);
        $owner = null;
        Route::get('/__test/reset', function () use (&$owner): never {
            $owner = $this->app->make(TenantContext::class);
            $owner->bind(17);
            $this->app->forgetScopedInstances();
            self::assertSame($owner, $this->app->make(TenantContext::class));
            abort(403);
        });
        $request = Request::create('/__test/reset');
        $response = $kernel->handle($request);
        self::assertSame(403, $response->getStatusCode());
        $this->app->forgetScopedInstances();
        $kernel->terminate($request, $response);
        self::assertNull($owner->currentOrNull());
        self::assertNull($this->app->make(TenantContext::class)->currentOrNull());
        $this->app->forgetScopedInstances();
        self::assertNotSame($owner, $this->app->make(TenantContext::class));
    }

    public static function cleanupOrders(): iterable
    {
        yield 'terminate the original' => [false];
        yield 'terminate the copy' => [true];
    }

    #[DataProvider('cleanupOrders')]
    public function test_termination_closes_all_copies_and_the_retained_container_request(bool $terminateCopy): void
    {
        $kernel = $this->app->make(Kernel::class);
        $request = Request::create('/internal/health');
        $response = $kernel->handle($request);
        self::assertSame(403, $response->getStatusCode());
        $copy = $request->duplicate();
        $retained = $copy->duplicate();
        $context = $this->app->make(TenantContext::class);
        $bound = $context->bind(17);
        $this->app->instance('request', $retained);
        $this->app['events']->listen(Terminating::class, function () use ($retained, $context, $bound): void {
            $this->app->forgetScopedInstances();
            self::assertSame($context, $this->app->make(TenantContext::class));
            self::assertSame($bound, RequestTenantScope::context($retained)->current());
        });
        $kernel->terminate($terminateCopy ? $copy : $request, $response);
        self::assertNull($context->currentOrNull());
        foreach ([$request, $copy, $retained] as $alias) {
            self::assertNull(RequestTenantScope::context($alias));
        }
        $this->app->forgetScopedInstances();
        $fresh = $this->app->make(TenantContext::class);
        self::assertNotSame($context, $fresh);
        self::assertNull($fresh->currentOrNull());
    }

    public function test_late_cleanup_of_a_sibling_preserves_the_binding_of_a_reused_request(): void
    {
        // A retained middleware object must still install a fresh scope per invocation.
        $this->app->instance(RequestTenantScope::class, $this->app->make(RequestTenantScope::class));
        $kernel = $this->app->make(Kernel::class);
        $request = Request::create('/internal/health');
        $response = $kernel->handle($request);
        $reused = $request->duplicate();
        $sibling = $request->duplicate();
        $context = $this->app->make(TenantContext::class);
        $first = $context->bind(17);
        $kernel->terminate($request, $response);

        $next = $kernel->handle($reused);
        self::assertSame(403, $next->getStatusCode());
        self::assertSame($context, RequestTenantScope::context($reused));
        $second = $context->bind(17);
        self::assertNotSame($first, $second);
        TenantHttpKernel::releaseRequestScope($sibling);
        self::assertSame($second, $context->currentOrNull());
        $kernel->terminate($reused, $next);
        self::assertNull($context->currentOrNull());
    }

    public function test_escaped_handle_and_termination_errors_release_context(): void
    {
        $context = $this->app->make(TenantContext::class);
        $kernel = $this->app->make(Kernel::class);
        Route::get('/__test/lifetime', static function () use ($context): never {
            $context->bind(17);
            abort(403);
        });
        foreach ([RequestHandled::class, Terminating::class] as $event) {
            $error = new \RuntimeException('Synthetic lifecycle failure');
            $request = Request::create('/__test/lifetime');
            $copy = null;
            $this->app['events']->listen($event, static function () use ($error, $context, $request, &$copy): never {
                $copy = $request->duplicate();
                self::assertSame($context, RequestTenantScope::context($copy));
                self::assertSame(17, $context->current()->value);
                throw $error;
            });
            try {
                $response = $kernel->handle($request);
                $kernel->terminate($request, $response);
                self::fail('Expected lifecycle failure');
            } catch (\RuntimeException $thrown) { self::assertSame($error, $thrown); }
            self::assertNull($context->currentOrNull());
            self::assertInstanceOf(Request::class, $copy);
            self::assertNull(RequestTenantScope::context($copy));
            $this->app['events']->forget($event);
        }
    }
}
