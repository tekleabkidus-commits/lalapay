<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Http\ResponseData;
use App\Kernel\Http\SuccessResponse;
use App\Kernel\Secrets\ReferenceEncrypter;
use App\Kernel\Secrets\SecretAccessAuditor;
use App\Kernel\Secrets\SecretReference;
use App\Kernel\Secrets\SecretStore;
use App\Kernel\Secrets\SecretUnavailableException;
use App\Kernel\Secrets\SecretValue;
use Illuminate\Contracts\Encryption\DecryptException;
use Illuminate\Contracts\Encryption\Encrypter;
use Illuminate\Contracts\Encryption\StringEncrypter;
use Illuminate\Contracts\Http\Kernel;
use Illuminate\Cookie\CookieValuePrefix;
use Illuminate\Cookie\Middleware\EncryptCookies;
use Illuminate\Encryption\Encrypter as LaravelEncrypter;
use Illuminate\Foundation\Events\Terminating;
use Illuminate\Foundation\Http\Events\RequestHandled;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use Illuminate\Support\Str;
use PHPUnit\Framework\Attributes\DataProvider;
use Symfony\Component\HttpFoundation\Cookie;
use Symfony\Component\HttpFoundation\Response;
use Tests\TestCase;

final class ReferenceEncrypterTest extends TestCase
{
    private const CURRENT = 'secret://ci/framework/app-key';
    private const PREVIOUS = 'secret://ci/framework/previous-key';

    public function test_container_binding_is_lazy_audited_and_never_writes_material_into_config(): void
    {
        [$store, $auditor] = $this->fixtures();
        $this->app->make('request')->attributes->set('correlation_id', 'corr-fixture-123456789');
        $service = $this->app->make(Encrypter::class);
        self::assertInstanceOf(ReferenceEncrypter::class, $service);
        self::assertInstanceOf(StringEncrypter::class, $service);
        self::assertSame(0, $store->reads);
        $ciphertext = $service->encryptString('synthetic payload');
        self::assertSame(1, $store->reads);
        self::assertSame('synthetic payload', $service->decryptString($ciphertext));
        self::assertSame(2, $store->reads);
        self::assertCount(2, $auditor->records);
        self::assertSame('RESOLVED', $auditor->records[0]['outcome']);
        self::assertSame('corr-fixture-123456789', $auditor->records[0]['correlation_id']);
        $config = var_export($this->app->make('config')->all(), true);
        self::assertStringNotContainsString($store->values[self::CURRENT]->reveal(), $config);
        self::assertNull($this->app->make('config')->get('app.key'));
        self::assertSame([], $this->app->make('config')->get('app.previous_keys'));
        self::assertSame(self::CURRENT, $this->app->make('config')->get('secrets.app_key_reference'));
    }

    public function test_http_tracking_id_reaches_encryption_audit_and_response(): void
    {
        [$store, $auditor] = $this->fixtures();
        $this->registerEncryptionProbe();
        foreach (['-'.str_repeat('a', 15), '_'.str_repeat('b', 63), 'corr-fixture-123456789', 'too-short', null] as $input) {
            $server = $input === null ? [] : ['HTTP_X_CORRELATION_ID' => $input];
            $response = $this->call('GET', '/__test/encryption', [], [], [], $server);
            $response->assertOk()->assertExactJson(['ok' => true]);
            $id = $response->headers->get('X-Correlation-Id');
            if ($input === null || $input === 'too-short') {
                self::assertMatchesRegularExpression('/^[0-9a-f-]{36}$/D', $id);
            } else {
                self::assertSame($input, $id);
            }
            $record = array_pop($auditor->records);
            self::assertSame($id, $record['correlation_id']);
            self::assertSame('RESOLVED', $record['outcome']);
            self::assertSame('framework.encryption', $record['consumer']);
            self::assertSame([], $auditor->records);
        }
        self::assertSame(5, $store->reads);
    }

    public function test_reused_encrypter_audits_only_active_http_work_under_its_request_id(): void
    {
        [, $auditor] = $this->fixtures();
        $this->registerEncryptionProbe();
        $encrypter = $this->app->make(StringEncrypter::class);
        $this->app['events']->listen(Terminating::class, static fn () => $encrypter->encryptString('termination fixture'));
        $kernel = $this->app->make(Kernel::class);
        foreach (['corr-encryption-first', 'corr-encryption-second'] as $id) {
            $request = Request::create('/__test/encryption', server: ['HTTP_X_CORRELATION_ID' => $id]);
            $response = $kernel->handle($request);
            self::assertSame(200, $response->getStatusCode());
            $kernel->terminate($request, $response);
            self::assertSame($request, $this->app->make('request'));
            $ciphertext = $encrypter->encryptString('separate operation');
            self::assertSame('separate operation', $encrypter->decryptString($ciphertext));
            $ids = array_column($auditor->records, 'correlation_id');
            self::assertCount(4, $ids);
            self::assertSame([$id, $id], array_slice($ids, 0, 2));
            self::assertTrue(Str::isUuid($ids[2]));
            self::assertTrue(Str::isUuid($ids[3]));
            self::assertNotSame($ids[2], $ids[3]);
            $auditor->records = [];
        }
    }

    public function test_unavailable_secret_audit_releases_the_id_when_request_handling_escapes(): void
    {
        [, $auditor] = $this->fixtures(false);
        $this->registerEncryptionProbe();
        $failure = new \RuntimeException('Synthetic request-handled failure.');
        $this->app['events']->listen(RequestHandled::class, static fn () => throw $failure);
        $id = '_corr-escaped-encryption';
        $request = Request::create('/__test/encryption', server: ['HTTP_X_CORRELATION_ID' => $id]);
        try {
            $this->app->make(Kernel::class)->handle($request);
            self::fail('The request listener must throw.');
        } catch (\RuntimeException $caught) {
            self::assertSame($failure, $caught);
        }
        try {
            $this->app->make(StringEncrypter::class)->encryptString('separate failure');
            self::fail('The unavailable store must deny encryption.');
        } catch (SecretUnavailableException $caught) {
            self::assertSame('Secret is unavailable.', $caught->getMessage());
        }
        self::assertSame(['UNAVAILABLE', 'UNAVAILABLE'], array_column($auditor->records, 'outcome'));
        self::assertSame($id, $auditor->records[0]['correlation_id']);
        self::assertTrue(Str::isUuid($auditor->records[1]['correlation_id']));
    }

    public function test_unavailable_store_records_the_request_id_even_when_it_starts_with_punctuation(): void
    {
        [, $auditor] = $this->fixtures(false);
        $this->registerEncryptionProbe();
        $id = '-fixture-unavailable';
        $this->withHeader('X-Correlation-Id', $id)->getJson('/__test/encryption')
            ->assertStatus(500)->assertJsonPath('code', 'INTERNAL_ERROR')
            ->assertHeader('X-Correlation-Id', $id)->assertJsonPath('correlation_id', $id);
        self::assertCount(1, $auditor->records);
        self::assertSame($id, $auditor->records[0]['correlation_id']);
        self::assertSame('UNAVAILABLE', $auditor->records[0]['outcome']);
    }

    private function registerEncryptionProbe(): void
    {
        Route::get('/__test/encryption', static function (StringEncrypter $encrypter): SuccessResponse {
            $encrypter->encryptString('synthetic payload');
            return new SuccessResponse(new class implements ResponseData {
                public function toResponseData(): array { return ['ok' => true]; }
            });
        });
    }

    public static function ciphers(): iterable
    {
        yield ['AES-256-CBC'];
        yield ['AES-256-GCM'];
    }

    #[DataProvider('ciphers')]
    public function test_outgoing_encryption_and_cookie_prefix_use_only_current_material(string $cipher): void
    {
        [$store, $auditor] = $this->fixtures();
        $this->app['config']->set('app.cipher', $cipher);
        $this->app['config']->set('secrets.previous_key_references', [self::PREVIOUS]);
        $service = $this->app->make(Encrypter::class);
        $key = random_bytes(32);
        $store->values[self::CURRENT] = new SecretValue('base64:'.base64_encode($key));
        $native = new LaravelEncrypter($key, $cipher);

        self::assertTrue(hash_equals($key, $service->getKey()));
        self::assertSame(['sample' => 1], $native->decrypt($service->encrypt(['sample' => 1])));
        self::assertSame('local text', $native->decryptString($service->encryptString('local text')));

        $response = new Response();
        $response->headers->setCookie(Cookie::create('sample', 'local value'));
        $outgoing = (new EncryptCookies($service))->handle(Request::create('/'), static fn () => $response);
        $cookie = $outgoing->headers->getCookies()[0];
        self::assertSame(CookieValuePrefix::create('sample', $key).'local value', $native->decryptString($cookie->getValue()));
        self::assertSame(5, $store->reads);
        self::assertSame(array_fill(0, 5, hash('sha256', self::CURRENT)), array_column($auditor->records, 'reference_sha256'));
        self::assertSame(array_fill(0, 5, 'RESOLVED'), array_column($auditor->records, 'outcome'));
    }

    public static function historicalOperations(): iterable
    {
        yield ['decrypt'];
        yield ['decryptString'];
        yield ['getAllKeys'];
        yield ['getPreviousKeys'];
    }

    #[DataProvider('historicalOperations')]
    public function test_historical_operations_still_require_all_configured_material(string $operation): void
    {
        [$store, $auditor] = $this->fixtures();
        $this->app['config']->set('secrets.previous_key_references', [self::PREVIOUS]);
        $service = $this->app->make(Encrypter::class);
        try {
            if (str_starts_with($operation, 'decrypt')) {
                $service->{$operation}('inert ciphertext');
            } else {
                $service->{$operation}();
            }
            self::fail('The missing configured history must deny this operation.');
        } catch (SecretUnavailableException $error) {
            self::assertSame('Secret is unavailable.', $error->getMessage());
        }
        self::assertSame(2, $store->reads);
        self::assertSame([hash('sha256', self::CURRENT), hash('sha256', self::PREVIOUS)], array_column($auditor->records, 'reference_sha256'));
        self::assertSame(['RESOLVED', 'UNAVAILABLE'], array_column($auditor->records, 'outcome'));
        self::assertSame($auditor->records[0]['correlation_id'], $auditor->records[1]['correlation_id']);
    }

    public function test_same_binding_resolves_new_material_each_operation_and_decrypts_through_previous_reference(): void
    {
        [$store, $auditor] = $this->fixtures();
        $old = $store->values[self::CURRENT];
        $store->values[self::PREVIOUS] = new SecretValue('base64:'.base64_encode(random_bytes(32)));
        $this->app->make('config')->set('secrets.previous_key_references', [self::PREVIOUS]);
        $service = $this->app->make(Encrypter::class);
        $oldCiphertext = $service->encryptString('before rotation');
        $store->values[self::PREVIOUS] = $old;
        $store->values[self::CURRENT] = new SecretValue('base64:'.base64_encode(random_bytes(32)));
        self::assertSame('before rotation', $service->decryptString($oldCiphertext));
        $newCiphertext = $service->encryptString('after rotation');
        self::assertSame('after rotation', $service->decryptString($newCiphertext));
        self::assertSame(6, $store->reads);
        $current = hash('sha256', self::CURRENT);
        $previous = hash('sha256', self::PREVIOUS);
        self::assertSame([$current, $current, $previous, $current, $current, $previous], array_column($auditor->records, 'reference_sha256'));
        foreach ($auditor->records as $metadata) {
            self::assertArrayNotHasKey('value', $metadata);
            self::assertArrayNotHasKey('reference', $metadata);
        }
    }

    public function test_framework_serialized_value_interface_roundtrips_without_caching_keys(): void
    {
        [$store] = $this->fixtures();
        $service = $this->app->make(Encrypter::class);
        $value = ['fixture' => 17, 'label' => 'local synthetic'];
        self::assertSame($value, $service->decrypt($service->encrypt($value)));
        self::assertSame(2, $store->reads);
    }

    public function test_unconfigured_encryption_fails_clearly_and_does_not_generate_a_key(): void
    {
        $this->app->make('config')->set('secrets.app_key_reference', null);
        $this->expectException(SecretUnavailableException::class);
        $this->expectExceptionMessage('Application encryption is not configured.');
        $this->app->make(Encrypter::class)->encryptString('fixture');
    }

    public function test_missing_store_fails_after_metadata_audit_without_material_or_vendor_details(): void
    {
        [, $auditor] = $this->fixtures(false);
        try {
            $this->app->make(Encrypter::class)->encryptString('fixture');
            self::fail('Unconfigured store must deny encryption.');
        } catch (SecretUnavailableException $error) {
            self::assertSame('Secret is unavailable.', $error->getMessage());
            self::assertNull($error->getPrevious());
        }
        self::assertSame('UNAVAILABLE', $auditor->records[0]['outcome']);
    }

    public function test_audit_failure_prevents_secret_release(): void
    {
        $this->fixtures();
        $this->app->instance(SecretAccessAuditor::class, new class implements SecretAccessAuditor {
            public function record(array $metadata): void { throw new \RuntimeException('synthetic-sensitive-audit-fixture'); }
        });
        try {
            $this->app->make(Encrypter::class)->encryptString('fixture');
            self::fail('Audit failure must deny encryption.');
        } catch (SecretUnavailableException $error) {
            self::assertSame('Secret access audit is unavailable.', $error->getMessage());
            self::assertNull($error->getPrevious());
            self::assertStringNotContainsString('synthetic-sensitive-audit-fixture', (string) $error);
        }
    }

    public function test_invalid_key_material_is_rejected_with_a_sanitized_error(): void
    {
        [$store] = $this->fixtures();
        $store->values[self::CURRENT] = new SecretValue('synthetic-invalid-key-material');
        try {
            $this->app->make(Encrypter::class)->encryptString('fixture');
            self::fail('Invalid key must fail.');
        } catch (SecretUnavailableException $error) {
            self::assertStringNotContainsString('synthetic-invalid-key-material', (string) $error);
            self::assertStringContainsString('unavailable or invalid', $error->getMessage());
        }
    }

    public function test_tampered_ciphertext_is_rejected_by_laravel(): void
    {
        $this->fixtures();
        $this->expectException(DecryptException::class);
        $this->app->make(Encrypter::class)->decryptString('tampered-fixture');
    }

    public function test_cipher_configuration_is_honored_and_unsupported_values_fail(): void
    {
        $this->fixtures();
        $config = $this->app->make('config');
        $config->set('app.cipher', 'AES-256-GCM');
        $service = $this->app->make(Encrypter::class);
        self::assertSame('gcm fixture', $service->decryptString($service->encryptString('gcm fixture')));
        $config->set('app.cipher', 'unsupported');
        $this->expectException(SecretUnavailableException::class);
        $this->expectExceptionMessage('Application cipher configuration is unsupported.');
        $this->app->make(Encrypter::class);
    }

    private function fixtures(bool $bindStore = true): array
    {
        $store = new class implements SecretStore {
            public int $reads = 0;
            public array $values = [];
            public function read(SecretReference $reference): SecretValue
            {
                $this->reads++;
                return $this->values[(string) $reference] ?? throw new SecretUnavailableException('Fixture missing.');
            }
        };
        $store->values[self::CURRENT] = new SecretValue('base64:'.base64_encode(random_bytes(32)));
        $auditor = new class implements SecretAccessAuditor {
            public array $records = [];
            public function record(array $metadata): void { $this->records[] = $metadata; }
        };
        $this->app->make('config')->set('secrets.app_key_reference', self::CURRENT);
        $this->app->make('config')->set('secrets.previous_key_references', []);
        if ($bindStore) { $this->app->instance(SecretStore::class, $store); }
        $this->app->instance(SecretAccessAuditor::class, $auditor);
        return [$store, $auditor];
    }
}
