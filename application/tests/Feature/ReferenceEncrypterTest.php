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
use Illuminate\Support\Facades\Route;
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
        self::assertSame(8, $store->reads);
        self::assertCount(8, $auditor->records);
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
