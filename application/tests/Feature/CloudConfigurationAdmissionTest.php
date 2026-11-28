<?php

declare(strict_types=1);

namespace Tests\Feature;

use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Symfony\Component\Process\Process;

final class CloudConfigurationAdmissionTest extends TestCase
{
    private const MARKER = 'inert-cloud-test-marker';
    private string $root;
    private string $relative;

    protected function setUp(): void
    {
        $this->root = dirname(__DIR__, 2);
        $this->relative = 'storage/framework/testing/e0-cloud-'.bin2hex(random_bytes(8));
        self::assertTrue(mkdir($this->root.'/'.$this->relative, 0700, true));
    }

    protected function tearDown(): void
    {
        $dir = $this->root.'/'.$this->relative;
        foreach (['config.php','.env'] as $name) {
            if (is_file($dir.'/'.$name)) {
                unlink($dir.'/'.$name);
            }
        }
        rmdir($dir);
    }

    /** @param list<string> $args @param array<string,string|false> $env */
    private function runPhp(array $args, array $env = []): Process
    {
        $env += [
            'APP_ENV' => 'ci', 'APP_CONFIG_CACHE' => $this->relative.'/config.php', 'LARAVEL_CLOUD' => '1',
            'LARAVEL_CLOUD_DISK_CONFIG' => false, 'LARAVEL_CLOUD_MANAGED_QUEUES_CONFIG' => false,
            'LARAVEL_CLOUD_EXCEPTIONS' => false, 'LARAVEL_CLOUD_LOG_SOCKET' => false,
            'DB_READ_HOST' => false, 'LOG_LEVEL' => false,
        ];
        $process = new Process([PHP_BINARY, ...$args], $this->root, $env);
        $process->setTimeout(30);
        $process->run();
        return $process;
    }

    public static function unsupportedInputs(): iterable
    {
        yield 'disk even when local remains selected' => [['LARAVEL_CLOUD_DISK_CONFIG' => json_encode([
            ['disk' => 'inert', 'access_key_id' => 'inert', 'access_key_secret' => self::MARKER,
                'bucket' => 'test', 'url' => null, 'endpoint' => null, 'is_default' => true],
        ], JSON_THROW_ON_ERROR), 'FILESYSTEM_DISK' => 'local']];
        yield 'managed queue' => [['LARAVEL_CLOUD_MANAGED_QUEUES_CONFIG' =>
            json_encode(['driver'=>'cloud','connection'=>['driver'=>'sqs','key'=>self::MARKER]], JSON_THROW_ON_ERROR)]];
        yield 'exception collection' => [['LARAVEL_CLOUD_EXCEPTIONS' =>
            json_encode(['capture_request_payload'=>true,'probe'=>self::MARKER], JSON_THROW_ON_ERROR)]];
        yield 'read replica' => [['DB_READ_HOST' => self::MARKER]];
        yield 'log destination' => [['LARAVEL_CLOUD_LOG_SOCKET' => 'unix:///tmp/'.self::MARKER]];
        yield 'unbounded log level' => [['LOG_LEVEL' => self::MARKER]];
    }

    /** @param array<string,string> $env */
    #[DataProvider('unsupportedInputs')]
    public function test_real_artisan_rejects_unapproved_inputs_before_cache(array $env): void
    {
        $process = $this->runPhp(['artisan','config:cache','--no-ansi'], $env);
        $this->assertDenied($process);
        self::assertFileDoesNotExist($this->root.'/'.$this->relative.'/config.php');
    }

    private function assertDenied(Process $process): void
    {
        self::assertSame(1, $process->getExitCode());
        self::assertStringContainsString('INTERNAL_ERROR: diagnostic details redacted.', $process->getOutput());
        $this->assertPrivate($process);
    }

    private function assertPrivate(Process $process): void
    {
        $text = $process->getOutput().$process->getErrorOutput();
        self::assertStringNotContainsString(self::MARKER, $text);
        self::assertStringNotContainsString('Stack trace', $text);
        self::assertStringNotContainsString('/vendor/laravel/', $text);
    }

    public function test_public_http_entry_denies_without_emitting_attachment_or_stack(): void
    {
        $this->assertHttpDenied(['DB_READ_HOST' => self::MARKER]);
    }

    /** @param array<string,string|false> $env */
    private function assertHttpDenied(array $env): void
    {
        $process = $this->runPhp(['-r', <<<'ENTRY'
            $_SERVER['REQUEST_METHOD']='GET'; $_SERVER['REQUEST_URI']='/internal/health';
            require 'public/index.php';
            exit(http_response_code() === 500 ? 0 : 1);
            ENTRY], $env);
        self::assertSame(0, $process->getExitCode());
        self::assertSame('INTERNAL_ERROR', json_decode($process->getOutput(), true, flags: JSON_THROW_ON_ERROR)['code']);
        $this->assertPrivate($process);
    }

    public function test_both_native_activation_sources_and_late_dotenv_inputs_are_checked(): void
    {
        foreach (['_ENV','_SERVER'] as $plane) {
            $source = 'unset($_ENV["LARAVEL_CLOUD"],$_SERVER["LARAVEL_CLOUD"]); $'.$plane.'["LARAVEL_CLOUD"]="1"; require "artisan";';
            $this->assertDenied($this->runPhp(['-r',$source,'--','config:cache','--no-ansi'], ['DB_READ_HOST'=>self::MARKER]));
        }
        file_put_contents($this->root.'/'.$this->relative.'/.env', 'DB_READ_HOST='.self::MARKER."\n");
        $source = <<<'ENTRY'
            require 'vendor/autoload.php'; $app = require 'bootstrap/app.php';
            $app->useEnvironmentPath(getenv('TEST_ENV_DIR'));
            exit($app->handleCommand(new Symfony\Component\Console\Input\ArgvInput));
            ENTRY;
        $process = $this->runPhp(['-r',$source,'--','config:cache','--no-ansi'],
            ['TEST_ENV_DIR'=>$this->root.'/'.$this->relative]);
        $this->assertDenied($process);
        self::assertFileDoesNotExist($this->root.'/'.$this->relative.'/config.php');
    }

    public function test_ordinary_and_metadata_free_cloud_cache_and_boot(): void
    {
        foreach (['1','true'] as $flag) {
            $env = ['LARAVEL_CLOUD'=>$flag, 'LOG_LEVEL'=>'warning'];
            if ($flag === 'true') {
                $env['DB_READ_HOST'] = self::MARKER;
            }
            $cache = $this->root.'/'.$this->relative.'/config.php';
            $build = $this->runPhp(['artisan','config:cache','--no-ansi'], $env);
            self::assertSame(0, $build->getExitCode());
            self::assertStringNotContainsString(self::MARKER, (string) file_get_contents($cache));
            $config = require $cache;
            self::assertSame(['local'], array_keys($config['filesystems']['disks']));
            self::assertSame([], $config['queue']['connections']);
            self::assertSame([], $config['database']['connections']);
            self::assertSame('stderr', $config['logging']['default']);
            self::assertSame($flag === '1', isset($config['logging']['channels']['laravel-cloud-socket']));
            self::assertArrayNotHasKey('_cloud', $config);
            $boot = $this->runPhp(['artisan','route:list','--json'], $env);
            self::assertSame(0, $boot->getExitCode());
            self::assertSame(['internal/health'], array_column(json_decode($boot->getOutput(), true, flags: JSON_THROW_ON_ERROR), 'uri'));
            $wiring = $this->runPhp(['-r', <<<'ENTRY'
                require 'vendor/autoload.php'; $app = require 'bootstrap/app.php';
                $app->make(Illuminate\Contracts\Http\Kernel::class)->bootstrap();
                echo json_encode([$app->bound(Illuminate\Foundation\Cloud\Events::class),
                    $app->bound(Illuminate\Foundation\Cloud\ExceptionReporter::class),
                    $app->bound(Illuminate\Foundation\Cloud\QueueConnector::class),
                    get_class($app['log']), get_class($app->make(Illuminate\Contracts\Debug\ExceptionHandler::class))]);
                ENTRY], $env);
            self::assertSame(0, $wiring->getExitCode());
            self::assertSame([$flag === '1',false,false,\App\Kernel\Diagnostics\SafeLogManager::class,
                \App\Kernel\Errors\SafeExceptionHandler::class],
                json_decode($wiring->getOutput(), true, flags: JSON_THROW_ON_ERROR));
            unlink($cache);
        }
    }

    public static function staleConfiguration(): iterable
    {
        yield 'same-name overwritten disk' => [['filesystems','disks','local'], ['driver'=>'s3', 'secret'=>self::MARKER]];
        yield 'nested attachment under local disk' => [['filesystems','disks','local','extra'], ['driver'=>'s3','secret'=>self::MARKER]];
        yield 'new disk' => [['filesystems','disks','hosted'], ['driver'=>'scoped', 'prefix'=>self::MARKER]];
        yield 'queue' => [['queue','connections','cloud'], ['driver'=>'cloud', 'fixture'=>self::MARKER]];
        yield 'database' => [['database','connections','app_rw'], ['read'=>['host'=>self::MARKER]]];
        yield 'exception reporter' => [['_cloud','exceptions'], ['fixture'=>self::MARKER]];
        yield 'log socket' => [['logging','channels','cloud'], ['with'=>['connectionString'=>self::MARKER], 'level'=>'info']];
    }

    /** @param list<string> $path @param array<string,mixed> $fixture */
    #[DataProvider('staleConfiguration')]
    public function test_old_ineligible_cache_is_rejected_without_cloud_input(array $path, array $fixture): void
    {
        $cache = $this->root.'/'.$this->relative.'/config.php';
        self::assertSame(0, $this->runPhp(['artisan','config:cache','--no-ansi'], ['LARAVEL_CLOUD'=>false])->getExitCode());
        $config = require $cache;
        $node = &$config;
        foreach ($path as $segment) {
            $node = &$node[$segment];
        }
        $node = $fixture;
        unset($node);
        file_put_contents($cache, '<?php return '.var_export($config,true).';');
        $original = hash_file('sha256', $cache);
        $process = $this->runPhp(['artisan','route:list','--json'], ['LARAVEL_CLOUD'=>false]);
        $this->assertDenied($process);
        $this->assertHttpDenied(['LARAVEL_CLOUD'=>false]);
        self::assertSame($original, hash_file('sha256', $cache));
    }
}
