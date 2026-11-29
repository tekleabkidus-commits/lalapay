<?php

declare(strict_types=1);

namespace Tests\Feature;

use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Symfony\Component\Process\Process;

final class EnvironmentPlaneBootTest extends TestCase
{
    private string $root;
    private string $dir;

    protected function setUp(): void
    {
        $this->root = dirname(__DIR__, 2);
        $this->dir = $this->root.'/storage/framework/testing/plane-'.bin2hex(random_bytes(8));
        self::assertTrue(mkdir($this->dir, 0700, true));
    }

    protected function tearDown(): void
    {
        foreach (['config.php', '.env'] as $file) {
            if (is_file($this->dir.'/'.$file)) { unlink($this->dir.'/'.$file); }
        }
        rmdir($this->dir);
    }

    private function runPhp(array $args, string|false $plane): Process
    {
        $process = new Process([PHP_BINARY, ...$args], $this->root, [
            'APP_ENV' => $plane, 'APP_CONFIG_CACHE' => 'storage/framework/testing/'.basename($this->dir).'/config.php',
            'APP_KEY_REFERENCE' => false, 'APP_PREVIOUS_KEY_REFERENCES' => false,
            'TEST_PLANE_ENV_DIR' => $this->dir,
        ]);
        $process->run();
        return $process;
    }

    private function buildCache(string $plane): void
    {
        $cache = $this->runPhp(['artisan', 'config:cache', '--no-ansi'], $plane);
        self::assertSame(0, $cache->getExitCode(), $cache->getErrorOutput());
    }

    public static function incompatibleProcessPlanes(): iterable
    {
        yield 'staging cache under production' => ['production'];
        yield 'unknown plane' => ['synthetic-unknown-plane'];
        yield 'empty selector' => [''];
        yield 'Laravel null selector' => ['(null)'];
        yield 'Laravel boolean selector' => ['false'];
    }

    #[DataProvider('incompatibleProcessPlanes')]
    public function test_cached_artisan_and_http_reject_incompatible_process_planes(string $plane): void
    {
        $this->buildCache('staging');
        $digest = hash_file('sha256', $this->dir.'/config.php');
        $cli = $this->runPhp(['artisan', 'route:list', '--json'], $plane);
        self::assertSame(1, $cli->getExitCode());
        self::assertStringContainsString('diagnostic details redacted.', $cli->getOutput());
        $http = $this->runPhp(['-r', <<<'ENTRY'
            $_SERVER['REQUEST_URI']='/internal/health';
            $_SERVER['REQUEST_METHOD']='GET';
            require 'public/index.php';
            exit(http_response_code() === 500 ? 0 : 1);
            ENTRY], $plane);
        self::assertSame(0, $http->getExitCode());
        $body = json_decode($http->getOutput(), true, flags: JSON_THROW_ON_ERROR);
        self::assertSame('INTERNAL_ERROR', $body['code']);
        self::assertNull($body['detail']);
        self::assertStringNotContainsString('synthetic-unknown-plane', $cli->getOutput().$cli->getErrorOutput().$http->getOutput().$http->getErrorOutput());
        self::assertSame($digest, hash_file('sha256', $this->dir.'/config.php'));
    }

    public function test_console_option_cannot_select_a_different_application_plane_or_cache_it(): void
    {
        $mismatch = $this->runPhp(['artisan', 'config:cache', '--env=production', '--no-ansi'], 'staging');
        self::assertSame(1, $mismatch->getExitCode());
        self::assertFileDoesNotExist($this->dir.'/config.php');
        $this->buildCache('staging');
        $cached = $this->runPhp(['artisan', 'route:list', '--json', '--env', 'production'], 'staging');
        self::assertSame(1, $cached->getExitCode());
    }

    public function test_cached_secret_plane_must_agree_with_the_application_even_without_a_runtime_selector(): void
    {
        $this->buildCache('staging');
        $path = $this->dir.'/config.php';
        $config = require $path;
        $config['secrets']['plane'] = 'production';
        file_put_contents($path, '<?php return '.var_export($config, true).';');
        $boot = $this->runPhp(['artisan', 'route:list', '--json'], false);
        self::assertSame(1, $boot->getExitCode());
        self::assertStringContainsString('diagnostic details redacted.', $boot->getOutput());
    }

    public function test_all_supported_planes_boot_consistently_fresh_and_cached(): void
    {
        foreach (['local', 'ci', 'staging', 'production'] as $plane) {
            $args = ['artisan', 'env', '--env='.$plane, '--no-ansi'];
            $fresh = $this->runPhp($args, $plane);
            self::assertSame(0, $fresh->getExitCode());
            $this->buildCache($plane);
            $cached = $this->runPhp($args, $plane);
            self::assertSame(0, $cached->getExitCode());
            self::assertSame($fresh->getOutput(), $cached->getOutput());
            unlink($this->dir.'/config.php');
        }
    }

    public function test_cached_plane_from_dotenv_can_boot_without_an_external_selector(): void
    {
        file_put_contents($this->dir.'/.env', "APP_ENV=staging\n");
        $build = $this->runPhp(['-r', <<<'ENTRY'
            require 'vendor/autoload.php'; $app = require 'bootstrap/app.php';
            $app->useEnvironmentPath(getenv('TEST_PLANE_ENV_DIR'));
            exit($app->handleCommand(new Symfony\Component\Console\Input\ArgvInput));
            ENTRY, '--', 'config:cache', '--no-ansi'], false);
        self::assertSame(0, $build->getExitCode());
        $boot = $this->runPhp(['artisan', 'env', '--no-ansi'], false);
        self::assertSame(0, $boot->getExitCode());
        self::assertStringContainsString('[staging]', $boot->getOutput());
    }
}
