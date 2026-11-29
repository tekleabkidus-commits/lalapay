<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Secrets\EnvironmentPlane;
use App\Kernel\Secrets\InMemoryLocalSecretStore;
use App\Kernel\Secrets\InvalidSecretReferenceException;
use App\Kernel\Secrets\SecretAccessAuditor;
use App\Kernel\Secrets\SecretAccessContext;
use App\Kernel\Secrets\SecretAccessDeniedException;
use App\Kernel\Secrets\SecretNamespacePolicy;
use App\Kernel\Secrets\SecretReference;
use App\Kernel\Secrets\SecretResolver;
use App\Kernel\Secrets\SecretStore;
use App\Kernel\Secrets\SecretUnavailableException;
use App\Kernel\Secrets\SecretValue;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class SecretResolverTest extends TestCase
{
    #[DataProvider('validReferences')]
    public function test_reference_preserves_canonical_identity(string $uri, EnvironmentPlane $plane, string $namespace, string $path): void
    {
        $reference = SecretReference::fromString($uri);

        self::assertSame($plane, $reference->plane);
        self::assertSame($namespace, $reference->namespace);
        self::assertSame($path, $reference->path);
        self::assertSame($uri, (string) $reference);
    }

    public static function validReferences(): iterable
    {
        yield 'local' => ['secret://local/framework/app_key', EnvironmentPlane::Local, 'framework', 'app_key'];
        yield 'ci' => ['secret://ci/database/runtime-password', EnvironmentPlane::Ci, 'database', 'runtime-password'];
        yield 'staging with four path segments' => ['secret://staging/provider/tenant_1/account-2/key/version_4', EnvironmentPlane::Staging, 'provider', 'tenant_1/account-2/key/version_4'];
        yield 'production' => ['secret://production/framework/app-key', EnvironmentPlane::Production, 'framework', 'app-key'];
    }

    #[DataProvider('invalidReferences')]
    public function test_malformed_reference_is_rejected_without_echoing_input(string $uri): void
    {
        $error = $this->captureFailure(static fn () => SecretReference::fromString($uri));

        self::assertInstanceOf(InvalidSecretReferenceException::class, $error);
        self::assertSame('Secret reference is invalid.', $error->getMessage());
        self::assertNull($error->getPrevious());
    }

    public static function invalidReferences(): iterable
    {
        yield 'empty' => [''];
        yield 'literal globalSandbox' => ['globalSandbox'];
        yield 'globalSandbox plane' => ['secret://globalSandbox/framework/app_key'];
        yield 'wrong scheme' => ['https://local/framework/app_key'];
        yield 'uppercase namespace' => ['secret://local/Framework/app_key'];
        yield 'uppercase path' => ['secret://local/framework/App_Key'];
        yield 'percent encoding' => ['secret://local/framework/app%5fkey'];
        yield 'query' => ['secret://local/framework/app_key?version=1'];
        yield 'fragment' => ['secret://local/framework/app_key#version'];
        yield 'userinfo' => ['secret://user@local/framework/app_key'];
        yield 'port' => ['secret://local:443/framework/app_key'];
        yield 'dot segment' => ['secret://local/framework/../app_key'];
        yield 'dot inside segment' => ['secret://local/framework/app.key'];
        yield 'empty path segment' => ['secret://local/framework/key//version'];
        yield 'five path segments' => ['secret://local/framework/one/two/three/four/five'];
        yield 'non-ASCII path' => ['secret://local/framework/clé'];
        yield 'leading underscore' => ['secret://local/framework/_key'];
        yield 'trailing slash' => ['secret://local/framework/key/'];
        yield 'control character' => ["secret://local/framework/key\n"];
    }

    public function test_policy_allows_only_its_plane_and_explicit_namespace(): void
    {
        $policy = new SecretNamespacePolicy(EnvironmentPlane::Local, ['framework']);
        $policy->assertAllows($this->reference());

        foreach ([
            'secret://ci/framework/app_key',
            'secret://local/database/password',
        ] as $uri) {
            $error = $this->captureFailure(static fn () => $policy->assertAllows(SecretReference::fromString($uri)));
            self::assertInstanceOf(SecretAccessDeniedException::class, $error);
            self::assertNull($error->getPrevious());
        }
    }

    public function test_invalid_namespace_policy_is_rejected(): void
    {
        foreach ([[], ['framework', 'framework'], ['role' => 'framework'], [42], ['*'], ['Framework'], ['../framework'], ['framework/app_key']] as $namespaces) {
            $error = $this->captureFailure(static fn () => new SecretNamespacePolicy(EnvironmentPlane::Local, $namespaces));
            self::assertInstanceOf(\InvalidArgumentException::class, $error);
        }
    }

    public function test_access_context_rejects_unsafe_identifiers(): void
    {
        foreach ([
            ['', 'corr-test-1'],
            ["consumer\nforged", 'corr-test-1'],
            ['framework', ''],
            ['framework', '_service-fixture-01'],
            ['framework', '-service-fixture-01'],
            ['framework', "corr\r\nforged"],
            ['framework', "corr\0forged"],
        ] as [$consumer, $correlationId]) {
            $error = $this->captureFailure(static fn () => new SecretAccessContext($consumer, $correlationId));
            self::assertInstanceOf(\InvalidArgumentException::class, $error);
            self::assertNull($error->getPrevious());
        }
    }

    public function test_resolver_returns_value_and_records_only_approved_metadata(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $auditor = new RecordingFixtureSecretAuditor();
        $reference = $this->reference();

        $result = $this->resolver($store, $auditor)->resolve($reference, $this->context());

        self::assertSame($secret, $result->reveal());
        self::assertSame(1, $store->reads);
        self::assertCount(1, $auditor->records);
        $this->assertMetadata($auditor->records[0], $reference, 'RESOLVED', $secret);
    }

    public function test_plane_denial_is_audited_before_any_adapter_read(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $auditor = new RecordingFixtureSecretAuditor();
        $reference = SecretReference::fromString('secret://ci/framework/app_key');

        $error = $this->captureFailure(fn () => $this->resolver($store, $auditor)->resolve($reference, $this->context()));

        self::assertInstanceOf(SecretAccessDeniedException::class, $error);
        self::assertSame(0, $store->reads);
        self::assertCount(1, $auditor->records);
        $this->assertMetadata($auditor->records[0], $reference, 'DENIED', $secret);
        $this->assertSafeError($error, $secret);
    }

    public function test_namespace_denial_is_audited_before_any_adapter_read(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $auditor = new RecordingFixtureSecretAuditor();
        $reference = SecretReference::fromString('secret://local/database/password');

        $error = $this->captureFailure(fn () => $this->resolver($store, $auditor)->resolve($reference, $this->context()));

        self::assertInstanceOf(SecretAccessDeniedException::class, $error);
        self::assertSame(0, $store->reads);
        self::assertCount(1, $auditor->records);
        $this->assertMetadata($auditor->records[0], $reference, 'DENIED', $secret);
        $this->assertSafeError($error, $secret);
    }

    public function test_adapter_exception_is_sanitized_and_does_not_retain_original_chain(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $store->failure = new \RuntimeException('backend leaked ' . $secret, 0, new \LogicException('nested ' . $secret));
        $auditor = new RecordingFixtureSecretAuditor();

        $error = $this->captureFailure(fn () => $this->resolver($store, $auditor)->resolve($this->reference(), $this->context()));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        self::assertSame(1, $store->reads);
        self::assertCount(1, $auditor->records);
        $this->assertMetadata($auditor->records[0], $this->reference(), 'UNAVAILABLE', $secret);
        $this->assertSafeError($error, $secret);
    }

    public function test_adapter_error_not_just_exception_is_sanitized(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $store->failure = new \Error('adapter error ' . $secret);
        $auditor = new RecordingFixtureSecretAuditor();

        $error = $this->captureFailure(fn () => $this->resolver($store, $auditor)->resolve($this->reference(), $this->context()));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        $this->assertSafeError($error, $secret);
        self::assertSame('UNAVAILABLE', $auditor->records[0]['outcome']);
    }

    public function test_audit_failure_denies_returning_resolved_material(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $auditor = new RecordingFixtureSecretAuditor();
        $auditor->failure = new \RuntimeException('auditor leaked ' . $secret);

        $error = $this->captureFailure(fn () => $this->resolver($store, $auditor)->resolve($this->reference(), $this->context()));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        self::assertSame(1, $store->reads);
        self::assertSame(1, $auditor->attempts);
        $this->assertSafeError($error, $secret);
    }

    public function test_denial_audit_failure_still_performs_no_adapter_read(): void
    {
        $secret = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($secret);
        $auditor = new RecordingFixtureSecretAuditor();
        $auditor->failure = new \RuntimeException('auditor leaked ' . $secret);
        $reference = SecretReference::fromString('secret://ci/framework/app_key');

        $error = $this->captureFailure(fn () => $this->resolver($store, $auditor)->resolve($reference, $this->context()));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        self::assertSame(0, $store->reads);
        self::assertSame(1, $auditor->attempts);
        $this->assertSafeError($error, $secret);
    }

    public function test_use_time_rotation_does_not_reuse_resolver_cache(): void
    {
        $first = $this->syntheticSecret();
        $second = $this->syntheticSecret();
        $store = new MutableFixtureSecretStore($first);
        $auditor = new RecordingFixtureSecretAuditor();
        $resolver = $this->resolver($store, $auditor);

        self::assertSame($first, $resolver->resolve($this->reference(), $this->context())->reveal());
        $store->value = $second;
        self::assertSame($second, $resolver->resolve($this->reference(), $this->context())->reveal());

        self::assertSame(2, $store->reads);
        self::assertCount(2, $auditor->records);
    }

    public function test_secret_value_reveals_only_on_explicit_request_and_redacts_common_outputs(): void
    {
        $secret = $this->syntheticSecret();
        $value = new SecretValue($secret);

        self::assertSame($secret, $value->reveal());
        self::assertInstanceOf(\JsonSerializable::class, $value);
        ob_start();
        try {
            var_dump($value);
            $dump = (string) ob_get_contents();
        } finally {
            ob_end_clean();
        }

        foreach ([
            (string) $value,
            json_encode($value, JSON_THROW_ON_ERROR),
            json_encode($value->__debugInfo(), JSON_THROW_ON_ERROR),
            $dump,
            print_r($value, true),
            var_export($value, true),
        ] as $output) {
            self::assertStringNotContainsString($secret, $output);
        }
    }

    public function test_secret_value_cannot_be_serialized(): void
    {
        $secret = $this->syntheticSecret();
        $error = $this->captureFailure(static fn () => serialize(new SecretValue($secret)));

        self::assertInstanceOf(\LogicException::class, $error);
        $this->assertSafeError($error, $secret);
    }

    public function test_empty_secret_value_is_unavailable(): void
    {
        $error = $this->captureFailure(static fn () => new SecretValue(''));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        self::assertNull($error->getPrevious());
    }

    public function test_local_adapter_supports_only_local_and_ci_fixture_planes(): void
    {
        foreach ([EnvironmentPlane::Local, EnvironmentPlane::Ci] as $plane) {
            $secret = $this->syntheticSecret();
            $reference = SecretReference::fromString('secret://' . $plane->value . '/framework/app_key');
            $store = new InMemoryLocalSecretStore($plane, [(string) $reference => $secret]);

            self::assertSame($secret, $store->read($reference)->reveal());
        }

        foreach ([EnvironmentPlane::Staging, EnvironmentPlane::Production] as $plane) {
            $error = $this->captureFailure(static fn () => new InMemoryLocalSecretStore($plane, []));
            self::assertInstanceOf(SecretAccessDeniedException::class, $error);
            self::assertNull($error->getPrevious());
        }
    }

    public function test_local_adapter_missing_reference_is_unavailable(): void
    {
        $store = new InMemoryLocalSecretStore(EnvironmentPlane::Local, []);
        $error = $this->captureFailure(fn () => $store->read($this->reference()));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        self::assertNull($error->getPrevious());
    }

    public function test_local_adapter_does_not_fall_back_to_another_namespace(): void
    {
        $secret = $this->syntheticSecret();
        $store = new InMemoryLocalSecretStore(EnvironmentPlane::Local, ['secret://local/database/app_key' => $secret]);
        $error = $this->captureFailure(fn () => $store->read($this->reference()));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        $this->assertSafeError($error, $secret);
    }

    public function test_local_adapter_rejects_cross_plane_reads(): void
    {
        $secret = $this->syntheticSecret();
        $store = new InMemoryLocalSecretStore(EnvironmentPlane::Local, [(string) $this->reference() => $secret]);
        $reference = SecretReference::fromString('secret://ci/framework/app_key');
        $error = $this->captureFailure(static fn () => $store->read($reference));

        self::assertInstanceOf(SecretAccessDeniedException::class, $error);
        $this->assertSafeError($error, $secret);
    }

    public function test_local_adapter_rejects_cross_plane_fixture_material(): void
    {
        $secret = $this->syntheticSecret();
        $error = $this->captureFailure(static fn () => new InMemoryLocalSecretStore(
            EnvironmentPlane::Local,
            ['secret://ci/framework/app_key' => $secret],
        ));

        self::assertInstanceOf(SecretAccessDeniedException::class, $error);
        $this->assertSafeError($error, $secret);
    }

    public function test_local_adapter_rejects_empty_fixture_material(): void
    {
        $error = $this->captureFailure(fn () => new InMemoryLocalSecretStore(
            EnvironmentPlane::Local,
            [(string) $this->reference() => ''],
        ));

        self::assertInstanceOf(SecretUnavailableException::class, $error);
        self::assertNull($error->getPrevious());
    }

    public function test_local_adapter_rejects_invalid_fixture_key_or_value_without_echoing_material(): void
    {
        $secret = $this->syntheticSecret();
        foreach ([
            [42 => $secret],
            [(string) $this->reference() => ['injected_material' => $secret]],
        ] as $fixtures) {
            $error = $this->captureFailure(static fn () => new InMemoryLocalSecretStore(
                EnvironmentPlane::Local,
                $fixtures,
            ));

            self::assertInstanceOf(SecretUnavailableException::class, $error);
            $this->assertSafeError($error, $secret);
        }
    }

    private function resolver(SecretStore $store, SecretAccessAuditor $auditor): SecretResolver
    {
        return new SecretResolver($store, $auditor, new SecretNamespacePolicy(EnvironmentPlane::Local, ['framework']));
    }

    private function reference(): SecretReference
    {
        return SecretReference::fromString('secret://local/framework/app_key');
    }

    private function context(): SecretAccessContext
    {
        return new SecretAccessContext('framework.runtime', 'corr-fixture-001');
    }

    private function syntheticSecret(): string
    {
        return 'synthetic-test-' . bin2hex(random_bytes(24));
    }

    private function captureFailure(callable $operation): \Throwable
    {
        try {
            $operation();
        } catch (\Throwable $error) {
            return $error;
        }

        self::fail('Expected the operation to fail without returning material.');
    }

    private function assertSafeError(\Throwable $error, string $secret): void
    {
        self::assertStringNotContainsString($secret, $error->getMessage());
        self::assertNull($error->getPrevious());
    }

    /** @param array<string, string> $metadata */
    private function assertMetadata(array $metadata, SecretReference $reference, string $outcome, string $secret): void
    {
        $keys = array_keys($metadata);
        sort($keys);
        self::assertSame(['consumer', 'correlation_id', 'namespace', 'outcome', 'plane', 'reference_sha256'], $keys);
        self::assertSame([
            // The audit plane identifies the resolver's runtime, including denied cross-plane attempts.
            'plane' => EnvironmentPlane::Local->value,
            'namespace' => $reference->namespace,
            'reference_sha256' => hash('sha256', (string) $reference),
            'consumer' => 'framework.runtime',
            'correlation_id' => 'corr-fixture-001',
            'outcome' => $outcome,
        ], [
            'plane' => $metadata['plane'],
            'namespace' => $metadata['namespace'],
            'reference_sha256' => $metadata['reference_sha256'],
            'consumer' => $metadata['consumer'],
            'correlation_id' => $metadata['correlation_id'],
            'outcome' => $metadata['outcome'],
        ]);
        foreach ($metadata as $value) {
            self::assertIsString($value);
        }
        $json = json_encode($metadata, JSON_THROW_ON_ERROR);
        self::assertStringNotContainsString($secret, $json);
        self::assertStringNotContainsString('secret://', $json);
    }
}

final class MutableFixtureSecretStore implements SecretStore
{
    public int $reads = 0;
    public ?\Throwable $failure = null;

    public function __construct(public string $value)
    {
    }

    public function read(SecretReference $reference): SecretValue
    {
        $this->reads++;
        if ($this->failure !== null) {
            throw $this->failure;
        }

        return new SecretValue($this->value);
    }
}

final class RecordingFixtureSecretAuditor implements SecretAccessAuditor
{
    public int $attempts = 0;
    /** @var list<array<string, string>> */
    public array $records = [];
    public ?\Throwable $failure = null;

    public function record(array $metadata): void
    {
        $this->attempts++;
        if ($this->failure !== null) {
            throw $this->failure;
        }

        $this->records[] = $metadata;
    }
}
