<?php

declare(strict_types=1);

namespace Tests\Feature;

use PHPUnit\Framework\TestCase;
use PHPUnit\Framework\Attributes\DataProvider;
use Symfony\Component\Process\Process;

final class ConfigCacheSafetyTest extends TestCase
{
    #[DataProvider('invalidReferences')]
    public function test_invalid_reference_is_rejected_before_cache_without_echoing_input(string $reference, string $variable = 'APP_KEY_REFERENCE'): void
    {
        $root = dirname(__DIR__, 2);
        $relative = 'storage/framework/testing/e0-invalid-ref-'.bin2hex(random_bytes(8));
        self::assertTrue(mkdir($root.'/'.$relative, 0700, true));
        $process = new Process([PHP_BINARY, 'artisan', 'config:cache', '--no-ansi'], $root, [
            'APP_CONFIG_CACHE' => $relative.'/config.php', 'APP_ENV' => 'ci',
            'APP_KEY_REFERENCE' => 'secret://ci/framework/app-key', $variable => $reference,
        ]);
        $process->setTimeout(30);
        $process->run();
        self::assertNotSame(0, $process->getExitCode());
        self::assertFileDoesNotExist($root.'/'.$relative.'/config.php');
        self::assertStringNotContainsString($reference, $process->getOutput().$process->getErrorOutput());
        self::assertStringContainsString('Secret', $process->getOutput().$process->getErrorOutput());
    }

    public static function invalidReferences(): iterable
    {
        yield 'raw synthetic material' => ['synthetic-not-a-reference-9f17c25a'];
        yield 'malformed escaping' => ['secret://ci/framework/%2e%2e/key'];
        yield 'wrong environment' => ['secret://production/framework/app-key'];
        yield 'wrong namespace' => ['secret://ci/forbidden/app-key'];
        yield 'non-string boolean' => ['true'];
        yield 'raw previous material' => ['synthetic-invalid-previous-material', 'APP_PREVIOUS_KEY_REFERENCES'];
        yield 'previous wrong environment' => ['secret://production/framework/previous-key', 'APP_PREVIOUS_KEY_REFERENCES'];
        yield 'previous empty list element' => ['secret://ci/framework/previous-key,', 'APP_PREVIOUS_KEY_REFERENCES'];
    }

    public function test_unset_and_explicit_empty_reference_remain_disabled_in_actual_cache(): void
    {
        foreach ([false, ''] as $reference) {
            $root = dirname(__DIR__, 2);
            $relative = 'storage/framework/testing/e0-unset-ref-'.bin2hex(random_bytes(8));
            self::assertTrue(mkdir($root.'/'.$relative, 0700, true));
            $process = new Process([PHP_BINARY, 'artisan', 'config:cache', '--no-ansi'], $root, [
                'APP_CONFIG_CACHE' => $relative.'/config.php', 'APP_ENV' => 'ci', 'APP_KEY_REFERENCE' => $reference,
            ]);
            $process->setTimeout(30);
            $process->run();
            self::assertSame(0, $process->getExitCode());
            $config = require $root.'/'.$relative.'/config.php';
            self::assertNull($config['secrets']['app_key_reference']);
            self::assertNull($config['app']['key']);
        }
    }

    public function test_real_config_cache_ignores_framework_raw_secret_environment_defaults(): void
    {
        $root = dirname(__DIR__, 2);
        // Laravel cache overrides are base-relative on Windows drive-letter paths.
        $relative = 'storage/framework/testing/e0-cache-'.bin2hex(random_bytes(8));
        $scratch = $root.'/'.$relative;
        self::assertTrue(mkdir($scratch, 0700, true));
        $cache = $scratch.'/config.php';
        $sentinel = 'synthetic-cache-probe-'.bin2hex(random_bytes(12));
        $reference = 'secret://ci/framework/app-key';
        $process = new Process([PHP_BINARY, 'artisan', 'config:cache', '--no-ansi'], $root, [
            'APP_CONFIG_CACHE' => $relative.'/config.php', 'APP_ENV' => 'ci',
            'APP_KEY_REFERENCE' => $reference,
            'APP_PREVIOUS_KEY_REFERENCES' => 'secret://ci/framework/previous-key',
            'APP_KEY' => $sentinel, 'APP_PREVIOUS_KEYS' => $sentinel,
            'DB_PASSWORD' => $sentinel, 'DB_URL' => $sentinel,
            'REDIS_PASSWORD' => $sentinel, 'REDIS_URL' => $sentinel,
            'AWS_SECRET_ACCESS_KEY' => $sentinel, 'MAIL_PASSWORD' => $sentinel,
            'MAIL_URL' => $sentinel, 'LOG_SLACK_WEBHOOK_URL' => $sentinel,
        ]);
        $process->setTimeout(30);
        $process->run();
        self::assertSame(0, $process->getExitCode(), 'Isolated config:cache must succeed. '.
            str_replace($sentinel, '[REDACTED_SYNTHETIC_VALUE]', $process->getOutput().$process->getErrorOutput()));
        self::assertFileExists($cache);
        $bytes = file_get_contents($cache);
        self::assertIsString($bytes);
        self::assertStringNotContainsString($sentinel, $bytes);
        self::assertStringNotContainsString($sentinel, $process->getOutput().$process->getErrorOutput());
        $config = require $cache;
        self::assertIsArray($config);
        self::assertNull($config['app']['key']);
        self::assertSame([], $config['app']['previous_keys']);
        self::assertSame('ci', $config['secrets']['plane']);
        self::assertSame($reference, $config['secrets']['app_key_reference']);
        self::assertSame(['secret://ci/framework/previous-key'], $config['secrets']['previous_key_references']);
        self::assertSame([], $config['database']['connections']);
        self::assertSame([], $config['database']['redis']);
        self::assertSame(['local'], array_keys($config['filesystems']['disks']));
        self::assertSame([], $config['queue']['connections']);
        self::assertSame([], $config['mail']['mailers']);

        // A second actual process boots from the isolated cached artifact.
        $boot = new Process([PHP_BINARY, 'artisan', 'route:list', '--json'], $root, [
            'APP_CONFIG_CACHE' => $relative.'/config.php', 'APP_ENV' => 'ci', 'APP_KEY' => $sentinel,
        ]);
        $boot->setTimeout(30);
        $boot->run();
        self::assertSame(0, $boot->getExitCode(), 'Cached application must boot.');
        self::assertStringNotContainsString($sentinel, $boot->getOutput().$boot->getErrorOutput());
        $routes = json_decode($boot->getOutput(), true, 512, JSON_THROW_ON_ERROR);
        self::assertCount(1, $routes);
        self::assertSame('internal/health', $routes[0]['uri']);
    }
}
