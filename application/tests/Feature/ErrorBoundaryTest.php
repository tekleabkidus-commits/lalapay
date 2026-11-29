<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Diagnostics\SafeLogManager;
use App\Kernel\Errors\ErrorCode;
use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Errors\StateConflictException;
use App\Kernel\Errors\TransientInfraException;
use App\Modules\SystemHealth\Http\Controllers\HealthController;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Auth\AuthenticationException;
use Illuminate\Contracts\Debug\ExceptionHandler;
use Illuminate\Contracts\Foundation\MaintenanceMode;
use Illuminate\Database\Eloquent\ModelNotFoundException;
use Illuminate\Database\PostgresConnection;
use Illuminate\Http\Exceptions\HttpResponseException;
use Illuminate\Http\Exceptions\ThrottleRequestsException;
use Illuminate\Routing\Middleware\SubstituteBindings;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\Facades\Route;
use Illuminate\Support\Facades\Validator;
use PHPUnit\Framework\Attributes\DataProvider;
use Psr\Log\LoggerInterface;
use Symfony\Component\Console\Output\BufferedOutput;
use Symfony\Component\HttpKernel\Exception\HttpException;
use Tests\TestCase;
use Throwable;

final class ErrorBoundaryTest extends TestCase
{
    private const SECRET = 'SYNTHETIC_secret_account_99881234_SELECT_password_FROM_accounts';
    private const ID = 'corr-synthetic-123456789';
    /** @var resource */
    private $stream;

    protected function setUp(): void
    {
        parent::setUp();
        $this->stream = fopen('php://memory', 'w+');
        $this->app['config']->set('logging.channels.stderr.with.stream', $this->stream);
        $this->app['config']->set('app.debug', true);
        $this->app->make('log')->forgetChannel('stderr');
    }

    protected function tearDown(): void
    {
        parent::tearDown();
        if (is_resource($this->stream)) { fclose($this->stream); }
    }

    /** @return iterable<string, array{Throwable, int, string, bool}> */
    public static function failures(): iterable
    {
        yield 'authentication' => [new AuthenticationException(self::SECRET), 401, 'UNAUTHENTICATED', false];
        yield 'authorization' => [new AuthorizationException(self::SECRET), 403, 'FORBIDDEN', false];
        yield 'hidden authorization' => [(new AuthorizationException(self::SECRET))->withStatus(404), 404, 'RESOURCE_NOT_FOUND', false];
        yield 'missing model' => [(new ModelNotFoundException())->setModel(self::SECRET, [self::SECRET]), 404, 'RESOURCE_NOT_FOUND', false];
        yield 'missing route' => [new HttpException(404, self::SECRET), 404, 'RESOURCE_NOT_FOUND', false];
        yield 'validation abort' => [new HttpException(422, self::SECRET), 422, 'VALIDATION_FAILED', false];
        yield 'state refresh' => [new StateConflictException(42), 409, 'STALE_RESOURCE_VERSION', false];
        yield 'state no version' => [new StateConflictException(), 409, 'STALE_RESOURCE_VERSION', false];
        yield 'known infrastructure' => [new TransientInfraException(new \RuntimeException(self::SECRET)), 503, 'SERVICE_UNAVAILABLE', true];
        yield 'disabled surface' => [new HttpException(503, self::SECRET), 503, 'SERVICE_UNAVAILABLE', true];
        yield 'tenant defect' => [new MissingTenantContextException(), 500, 'MISSING_TENANT_CONTEXT', false];
        yield 'unexpected' => [new \RuntimeException(self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'engine error' => [new \Error(self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'secret reference' => [new \App\Kernel\Secrets\InvalidSecretReferenceException(self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'secret unavailable' => [new \App\Kernel\Secrets\SecretUnavailableException(self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'secret access' => [new \App\Kernel\Secrets\SecretAccessDeniedException(self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'no invented media code' => [new HttpException(415, self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'rate limit' => [new HttpException(429, self::SECRET, null, ['Retry-After' => '60', 'X-Secret' => self::SECRET]), 429, 'RATE_LIMITED', true];
        $throttled = new \Illuminate\Http\Response(self::SECRET, 429, ['Retry-After' => '60', 'X-Secret' => self::SECRET]);
        yield 'rate limit from native header bag' => [
            new ThrottleRequestsException(self::SECRET, null, $throttled->headers->all()), 429, 'RATE_LIMITED', true,
        ];
        yield 'rate limit from raw response' => [new HttpResponseException($throttled), 429, 'RATE_LIMITED', true];
        yield 'multiple retry intervals' => [
            new HttpException(429, self::SECRET, null, ['Retry-After' => ['60', '61']]), 500, 'INTERNAL_ERROR', false,
        ];
        yield 'zero throttle interval' => [
            new HttpException(429, self::SECRET, null, ['Retry-After' => ['0']]), 500, 'INTERNAL_ERROR', false,
        ];
        yield 'throttle does not accept date' => [new HttpException(429, self::SECRET, null, ['Retry-After' => 'Sun, 06 Nov 1994 08:49:37 GMT']), 500, 'INTERNAL_ERROR', false];
        yield 'ambiguous case-variant service hints' => [new HttpException(503, self::SECRET, null, ['Retry-After' => '30', 'retry-after' => '60']), 503, 'SERVICE_UNAVAILABLE', true];
        yield 'unrelated status ignores hint' => [new HttpException(403, self::SECRET, null, ['Retry-After' => '5']), 403, 'FORBIDDEN', false];
        yield 'rate metadata absent' => [new HttpException(429, self::SECRET), 500, 'INTERNAL_ERROR', false];
        yield 'rate metadata unsafe' => [new HttpException(429, self::SECRET, null, ['Retry-After' => self::SECRET]), 500, 'INTERNAL_ERROR', false];
        yield 'response exception cannot bypass' => [new HttpResponseException(new \Illuminate\Http\Response(self::SECRET, 200)), 500, 'INTERNAL_ERROR', false];
    }

    #[DataProvider('failures')]
    public function test_actual_http_pipeline_maps_and_redacts(Throwable $error, int $status, string $code, bool $retryable): void
    {
        Route::get('/__test/failure', static function () use ($error): never { throw $error; });
        $response = $this->withHeader('X-Correlation-Id', self::ID)->getJson('/__test/failure');
        $response->assertStatus($status)->assertHeader('Content-Type', 'application/problem+json')
            ->assertHeader('X-Correlation-Id', self::ID)->assertJsonPath('code', $code)
            ->assertJsonPath('correlation_id', self::ID)->assertJsonPath('detail', null)->assertJsonPath('retryable', $retryable);
        $body = $response->json();
        $keys = ['code', 'message', 'detail', 'correlation_id', 'retryable'];
        if ($code === 'VALIDATION_FAILED') { $keys[] = 'fields'; }
        if ($error instanceof StateConflictException && $error->resourceVersion !== null) {
            $keys[] = 'resource_version';
            $response->assertJsonPath('resource_version', 42);
        }
        self::assertSame($keys, array_keys($body));
        self::assertFalse($response->headers->has('X-Secret'));
        self::assertSame($code === 'RATE_LIMITED' ? '60' : null, $response->headers->get('Retry-After'));
        self::assertStringNotContainsString(self::SECRET, $response->getContent());
        $logs = $this->logs();
        self::assertNotEmpty($logs);
        foreach ($logs as $log) {
            self::assertSame(self::ID, $log['correlation_id']);
            self::assertSame($code, $log['context']['code']);
            self::assertSame('application.error', $log['event']);
            self::assertSame(\App\Kernel\Diagnostics\DiagnosticCause::fromThrowable($error)->value, $log['context']['cause']);
        }
    }

    public function test_maintenance_read_preserves_operator_retry_hint_in_safe_problem(): void
    {
        $maintenance = $this->createStub(MaintenanceMode::class);
        $maintenance->method('active')->willReturn(true);
        $maintenance->method('data')->willReturn(['retry' => 27, 'refresh' => 5, 'template' => self::SECRET]);
        $this->app->instance(MaintenanceMode::class, $maintenance);
        $this->withHeader('X-Correlation-Id', self::ID);
        foreach ([$this->getJson('/internal/health'), $this->get('/internal/health')] as $response) {
            $response->assertStatus(503)->assertHeader('Retry-After', '27')->assertHeaderMissing('Refresh')
                ->assertHeader('Content-Type', 'application/problem+json')->assertHeader('X-Correlation-Id', self::ID)
                ->assertJsonPath('code', 'SERVICE_UNAVAILABLE')->assertJsonPath('retryable', true);
            self::assertStringNotContainsString(self::SECRET, $response->getContent());
        }
    }

    public static function unavailableRetryHints(): iterable
    {
        yield 'zero' => ['0', '0'];
        yield 'decimal interval' => ['120', '120'];
        yield 'leading zeroes' => ['0003', '3'];
        yield 'HTTP date' => ['Sun, 06 Nov 1994 08:49:37 GMT', 'Sun, 06 Nov 1994 08:49:37 GMT'];
        yield 'single header value array' => [['30'], '30'];
        yield 'no hint' => [null, null];
        yield 'unknown text' => [self::SECRET, null];
        yield 'nonexistent date' => ['Fri, 31 Feb 2025 12:00:00 GMT', null];
        yield 'inconsistent weekday' => ['Tue, 06 Nov 1994 08:49:37 GMT', null];
        yield 'multiple delays' => [['12', '13'], null];
    }

    #[DataProvider('unavailableRetryHints')]
    public function test_native_and_raw_read_failures_only_publish_one_valid_retry_hint(
        string|array|null $value, ?string $expected
    ): void {
        $headers = ['X-Fixture-Private' => self::SECRET];
        if ($value !== null) { $headers['rEtRy-AfTeR'] = $value; }
        Route::get('/__test/unavailable', static function () use ($headers): never {
            throw new HttpException(503, self::SECRET, null, $headers);
        });
        Route::get('/__test/unavailable-raw', static fn () => response(self::SECRET, 503, $headers));
        foreach (['/__test/unavailable', '/__test/unavailable-raw'] as $path) {
            $response = $this->withHeader('X-Correlation-Id', self::ID)->getJson($path)
                ->assertStatus(503)->assertJsonPath('code', 'SERVICE_UNAVAILABLE')
                ->assertJsonPath('retryable', true)->assertJsonPath('correlation_id', self::ID)
                ->assertHeaderMissing('X-Fixture-Private');
            self::assertSame($expected, $response->headers->get('Retry-After'));
            self::assertStringNotContainsString(self::SECRET, $response->getContent());
        }
    }

    public function test_missing_bound_route_resource_matches_an_unregistered_resource(): void
    {
        Route::get('/__test/catalog/{code}', static function (ErrorCode $code): never {
            throw new AuthorizationException();
        })->middleware(SubstituteBindings::class);
        $this->withHeader('X-Correlation-Id', self::ID);
        $unknown = $this->getJson('/__test/unregistered')->assertNotFound();
        $this->getJson('/__test/catalog/'.self::SECRET)
            ->assertNotFound()->assertExactJson($unknown->json())
            ->assertHeader('Content-Type', 'application/problem+json')->assertHeader('X-Correlation-Id', self::ID);
        $this->getJson('/__test/catalog/RESOURCE_NOT_FOUND')->assertForbidden()->assertJsonPath('code', 'FORBIDDEN');
        self::assertSame(['RESOURCE_NOT_FOUND', 'RESOURCE_NOT_FOUND', 'FORBIDDEN'], array_column(array_column($this->logs(), 'context'), 'code'));
    }

    /** @return iterable<string, array{string, int, int, string}> */
    public static function resourceLookupOutcomes(): iterable
    {
        yield 'empty firstOrFail' => ['firstOrFail', 0, 404, 'RESOURCE_NOT_FOUND'];
        yield 'empty sole' => ['sole', 0, 404, 'RESOURCE_NOT_FOUND'];
        yield 'ambiguous sole' => ['sole', 2, 500, 'INTERNAL_ERROR'];
    }

    #[DataProvider('resourceLookupOutcomes')]
    public function test_query_builder_lookup_reports_absence_separately_from_ambiguity(string $method, int $count, int $status, string $code): void
    {
        // Only the returned rows are substituted. Laravel's query builder decides the outcome.
        $connection = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static function (): never { throw new \LogicException('Unexpected database I/O'); }])
            ->onlyMethods(['select'])->getMock();
        $connection->expects(self::once())->method('select')->willReturn(array_fill(0, $count, (object) ['id' => 1]));
        Route::get('/__test/lookup', static function () use ($method, $connection): never {
            $lookup = $connection->table('resource_probe');
            if ($method === 'firstOrFail') { $lookup->firstOrFail(message: self::SECRET); }
            else { $lookup->sole(); }
            throw new \LogicException('Unexpected successful lookup');
        });
        $this->withHeader('X-Correlation-Id', self::ID)->getJson('/__test/lookup')
            ->assertStatus($status)->assertHeader('Content-Type', 'application/problem+json')->assertHeader('X-Correlation-Id', self::ID)
            ->assertExactJson(['code' => $code, 'message' => $status === 404 ? 'Resource not found.' : 'An internal error occurred.',
                'detail' => null, 'correlation_id' => self::ID, 'retryable' => false]);
        $logs = $this->logs();
        self::assertCount(1, $logs);
        self::assertSame($code, $logs[0]['context']['code']);
        self::assertSame(self::ID, $logs[0]['correlation_id']);
    }

    public function test_framework_validation_does_not_echo_dynamic_fields_or_custom_messages(): void
    {
        Route::post('/__test/validate', static function (): void {
            Validator::make([], [self::SECRET => 'required'], ['required' => self::SECRET])->validate();
        });
        $response = $this->withHeaders(['X-Correlation-Id' => self::ID, 'Authorization' => 'Bearer '.self::SECRET])
            ->postJson('/__test/validate', ['payment_account' => self::SECRET]);
        $response->assertStatus(422)->assertExactJson(['code' => 'VALIDATION_FAILED', 'message' => 'Input is invalid.',
            'detail' => null, 'correlation_id' => self::ID, 'retryable' => false,
            'fields' => ['_request' => ['One or more fields are invalid.']]]);
        $this->logs();
    }

    public function test_actual_health_controller_query_dto_and_log_share_correlation_without_enabling_guard(): void
    {
        // This route/permission exists only in this isolated test application.
        Route::get('/__test/health', HealthController::class);
        Gate::swap(new \Illuminate\Auth\Access\Gate($this->app, static fn (): null => null));
        Gate::define('view-system-health', static fn (?object $user = null): bool => true);
        $response = $this->withHeader('X-Correlation-Id', self::ID)->getJson('/__test/health?probe=boot');
        $response->assertOk()->assertJsonPath('status', 'booted')->assertJsonPath('correlation_id', self::ID)
            ->assertHeader('X-Correlation-Id', self::ID);
        $logs = $this->logs();
        self::assertCount(1, $logs);
        self::assertSame('health.query.completed', $logs[0]['event']);
        self::assertSame('SystemHealth', $logs[0]['module']);
        self::assertSame(self::ID, $logs[0]['correlation_id']);
        $this->getJson('/__test/health?probe='.self::SECRET)->assertStatus(422)
            ->assertJsonPath('fields', ['probe' => ['Input is invalid.']]);
        $this->getJson('/internal/health')->assertForbidden();
    }

    public function test_missing_invalid_and_duplicate_identifiers_mint_and_do_not_leak_between_requests(): void
    {
        foreach ([null, 'short', str_repeat('x', 65), self::ID . ',other', '<unsafe>', ['corr-synthetic-aaaaaaaa', 'corr-synthetic-bbbbbbbb']] as $incoming) {
            $server = $incoming === null ? [] : ['HTTP_X_CORRELATION_ID' => $incoming];
            $response = $this->call('GET', '/unregistered', [], [], [], $server);
            $response->assertNotFound();
            $id = $response->headers->get('X-Correlation-Id');
            self::assertMatchesRegularExpression('/\A[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\z/', $id);
            self::assertSame($id, $response->json('correlation_id'));
            self::assertNotSame($previous ?? null, $id);
            $previous = $id;
        }
        $logs = $this->logs();
        self::assertCount(6, array_unique(array_column($logs, 'correlation_id')));
    }

    public function test_logger_boundary_drops_free_text_nested_keys_objects_and_extra(): void
    {
        self::assertInstanceOf(SafeLogManager::class, $this->app->make('log'));
        $object = new class implements \JsonSerializable {
            public function jsonSerialize(): mixed { throw new \LogicException('Should never serialize diagnostic objects'); }
        };
        $this->app->make('log')->channel('stderr')->getLogger()->pushProcessor(static function (\Monolog\LogRecord $record): \Monolog\LogRecord {
            $record->extra = [self::SECRET => self::SECRET];
            return $record;
        });
        Route::post('/__test/log', function () use ($object) {
            $this->app->make(LoggerInterface::class)->warning(self::SECRET, [self::SECRET => [
                'Authorization' => self::SECRET, 'exception' => new \RuntimeException(self::SECRET), 'object' => $object],
                'diagnostic' => ['correlation_id' => self::SECRET], 'code' => self::SECRET]);
            return new \App\Kernel\Http\SuccessResponse(new class implements \App\Kernel\Http\ResponseData {
                public function toResponseData(): array { return ['ok' => true]; }
            });
        });
        $this->withHeader('X-Correlation-Id', self::ID)->postJson('/__test/log', ['account' => self::SECRET])->assertOk();
        $logs = $this->logs();
        self::assertSame('diagnostic.redacted', $logs[0]['event']);
        self::assertSame(self::ID, $logs[0]['correlation_id']);
        self::assertNull($logs[0]['context']['code']);
    }

    public function test_emergency_channel_uses_the_same_redaction_boundary(): void
    {
        $this->app['config']->set('logging.channels.stderr.driver', 'missing-driver');
        $this->app['config']->set('logging.channels.emergency.path', $this->stream);
        $this->app->make('log')->forgetChannel('stderr');
        $this->app->make(LoggerInterface::class)->error(self::SECRET, ['exception' => new \RuntimeException(self::SECRET)]);
        $logs = $this->logs();
        self::assertGreaterThanOrEqual(2, count($logs));
        foreach ($logs as $log) { self::assertSame('diagnostic.redacted', $log['event']); }
    }

    public function test_raw_json_success_and_failure_responses_cannot_bypass_owned_contracts(): void
    {
        foreach ([200, 403, 404, 422, 500] as $status) {
            Route::get('/__test/raw/'.$status, static fn () => response()->json(['secret' => self::SECRET], $status));
            $response = $this->getJson('/__test/raw/'.$status);
            $response->assertStatus($status === 200 ? 500 : $status);
            self::assertStringNotContainsString(self::SECRET, $response->getContent());
            self::assertArrayHasKey('correlation_id', $response->json());
        }
        $this->logs();
    }

    public function test_identifier_syntax_bounds_and_handler_fallback_before_middleware(): void
    {
        foreach ([str_repeat('a', 16), str_repeat('Z', 64)] as $incoming) {
            $this->withHeader('X-Correlation-Id', $incoming)->getJson('/absent')->assertHeader('X-Correlation-Id', $incoming);
        }
        $request = \Illuminate\Http\Request::create('/before-middleware');
        $response = $this->app->make(ExceptionHandler::class)->render($request, new \RuntimeException(self::SECRET));
        self::assertNotEmpty($response->headers->get('X-Correlation-Id'));
        self::assertSame($request->attributes->get('correlation_id'), $response->getData(true)['correlation_id']);
        self::assertStringNotContainsString(self::SECRET, $response->getContent());
    }

    public function test_actual_logger_failure_prevents_health_handler_returning_success(): void
    {
        $handler = new class extends \Monolog\Handler\AbstractProcessingHandler {
            protected function write(\Monolog\LogRecord $record): void { throw new \RuntimeException('Synthetic sink unavailable'); }
        };
        $this->app->make('log')->channel('stderr')->getLogger()->pushHandler($handler);
        $query = new \App\Modules\SystemHealth\Application\Queries\HealthQuery(\App\Kernel\Correlation\CorrelationId::mint());
        $this->expectException(\RuntimeException::class);
        $this->expectExceptionMessage('Synthetic sink unavailable');
        $this->app->make(\App\Modules\SystemHealth\Application\Handlers\HealthQueryHandler::class)->handle($query);
    }

    public function test_exception_hooks_and_console_cannot_expose_custom_payload(): void
    {
        $error = new class(self::SECRET) extends \RuntimeException {
            public bool $hookCalled = false;
            public function render(): mixed { $this->hookCalled = true; return response(self::SECRET); }
            public function report(): void { $this->hookCalled = true; }
            public function context(): array { $this->hookCalled = true; return ['secret' => self::SECRET]; }
        };
        Route::get('/__test/hooks', static function () use ($error): never { throw $error; });
        $this->getJson('/__test/hooks')->assertStatus(500)->assertJsonPath('code', 'INTERNAL_ERROR');
        self::assertFalse($error->hookCalled);
        $output = new BufferedOutput();
        $this->app->make(ExceptionHandler::class)->renderForConsole($output, $error);
        self::assertSame('INTERNAL_ERROR: diagnostic details redacted.' . PHP_EOL, $output->fetch());
        $this->logs();
    }

    /** @return list<array<string, mixed>> */
    private function logs(): array
    {
        rewind($this->stream);
        $text = stream_get_contents($this->stream);
        self::assertStringNotContainsString(self::SECRET, $text);
        self::assertStringNotContainsString('stack', $text);
        self::assertStringNotContainsString('"Authorization":', $text);
        return $text === '' ? [] : array_map(static fn (string $line): array => json_decode($line, true, flags: JSON_THROW_ON_ERROR), explode("\n", trim($text)));
    }
}
