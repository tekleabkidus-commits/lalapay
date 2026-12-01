<?php

declare(strict_types=1);

namespace Tests\Feature;

use Illuminate\Filesystem\Filesystem;
use PHPUnit\Framework\TestCase;
use Symfony\Component\Process\Process;

final class PublicMaintenanceTest extends TestCase
{
    private string $root;
    private string $fixture;

    protected function setUp(): void
    {
        $this->root = dirname(__DIR__, 2);
        $this->fixture = sys_get_temp_dir().'/lalapay-maintenance-'.bin2hex(random_bytes(8));
        foreach (['vendor', 'bootstrap', 'public', 'storage/framework/views'] as $dir) {
            self::assertTrue(mkdir($this->fixture.'/'.$dir, 0700, true));
        }
        copy($this->root.'/public/index.php', $this->fixture.'/public/index.php');
        file_put_contents($this->fixture.'/vendor/autoload.php', '<?php require '.var_export($this->root.'/vendor/autoload.php', true).';');
        file_put_contents($this->fixture.'/bootstrap/app.php', <<<'ENTRY'
            <?php
            $app = require getenv('TEST_APP_ROOT').'/bootstrap/app.php';
            $app->make('events')->listen(Illuminate\Foundation\Http\Events\RequestHandled::class, static function ($event): void {
                file_put_contents(getenv('TEST_ENTRY_DIR').'/response.json', json_encode([
                    'status' => $event->response->getStatusCode(),
                    'type' => $event->response->headers->get('Content-Type'),
                    'correlation' => $event->response->headers->get('X-Correlation-Id'),
                    'retry' => $event->response->headers->get('Retry-After'),
                    'location' => $event->response->headers->get('Location'),
                    'accept' => $event->request->headers->get('Accept'),
                ], JSON_THROW_ON_ERROR));
            });
            return $app;
            ENTRY);
    }

    protected function tearDown(): void
    {
        (new Filesystem())->deleteDirectory($this->fixture);
    }

    private function runPhp(array $args, array $env = []): Process
    {
        $process = new Process([PHP_BINARY, ...$args], $this->root, $env + [
            'APP_ENV' => 'ci', 'LARAVEL_STORAGE_PATH' => $this->fixture.'/storage',
            'TEST_APP_ROOT' => $this->root, 'TEST_ENTRY_DIR' => $this->fixture,
        ]);
        $process->run();
        return $process;
    }

    private function entry(string|false $accept, string|false $id, bool $expectFailure = false): Process
    {
        $capture = $this->fixture.'/response.json';
        if (is_file($capture)) { unlink($capture); }
        return $this->runPhp(['-d', 'display_errors=1', '-r', <<<'ENTRY'
            $_SERVER['REQUEST_METHOD'] = 'GET';
            $_SERVER['REQUEST_URI'] = '/internal/health';
            foreach (['HTTP_ACCEPT' => 'TEST_ACCEPT', 'HTTP_X_CORRELATION_ID' => 'TEST_ID'] as $header => $variable) {
                if (($value = getenv($variable)) !== false) { $_SERVER[$header] = $value; }
            }
            register_shutdown_function(static function (): void {
                file_put_contents(getenv('TEST_ENTRY_DIR').'/status', (string) http_response_code());
            });
            try {
                require getenv('TEST_ENTRY_DIR').'/public/index.php';
            } catch (Throwable $error) {
                if (!getenv('TEST_EXPECT_FAILURE') || $error->getMessage() !== 'Synthetic maintenance test failure.') {
                    throw $error;
                }
                exit(72);
            }
            ENTRY], ['TEST_ACCEPT' => $accept, 'TEST_ID' => $id, 'TEST_EXPECT_FAILURE' => $expectFailure ? '1' : false]);
    }

    public function test_artisan_prerendered_outage_reaches_the_owned_problem_for_all_accept_headers(): void
    {
        foreach ([[], ['--redirect=/maintenance-notice']] as $presentation) {
            $down = $this->runPhp(['artisan', 'down', '--render=errors::503', '--retry=27', ...$presentation]);
            self::assertSame(0, $down->getExitCode(), $down->getErrorOutput());
            self::assertFileExists($this->fixture.'/storage/framework/maintenance.php');
            foreach (['text/html', 'application/json', false] as $accept) {
                $id = $accept === false ? false : 'corr-fixture-maintenance';
                $response = $this->entry($accept, $id);
                self::assertSame(0, $response->getExitCode(), $response->getErrorOutput());
                self::assertSame('503', file_get_contents($this->fixture.'/status'));
                self::assertFileExists($this->fixture.'/response.json');
                $meta = json_decode(file_get_contents($this->fixture.'/response.json'), true, flags: JSON_THROW_ON_ERROR);
                $body = json_decode($response->getOutput(), true, flags: JSON_THROW_ON_ERROR);
                self::assertSame('SERVICE_UNAVAILABLE', $body['code']);
                self::assertTrue($body['retryable']);
                self::assertNull($body['detail']);
                self::assertSame($meta['correlation'], $body['correlation_id']);
                if ($id === false) {
                    self::assertMatchesRegularExpression('/^[0-9a-f-]{36}$/D', $body['correlation_id']);
                } else {
                    self::assertSame($id, $meta['correlation']);
                }
                self::assertSame('27', $meta['retry']);
                self::assertSame('application/problem+json', $meta['type']);
                self::assertNull($meta['location']);
                self::assertSame($accept === false ? null : $accept, $meta['accept']);
            }
        }
        self::assertSame(0, $this->runPhp(['artisan', 'up'])->getExitCode());
        $healthy = $this->entry('text/html', 'corr-fixture-maintenance');
        self::assertSame('FORBIDDEN', json_decode($healthy->getOutput(), true, flags: JSON_THROW_ON_ERROR)['code']);
        self::assertSame('403', file_get_contents($this->fixture.'/status'));
    }

    public function test_a_declined_fallback_and_post_dispatch_failure_preserve_the_original_exception(): void
    {
        self::assertSame(0, $this->runPhp(['artisan', 'down', '--render=errors::503'])->getExitCode());
        $bootstrap = $this->fixture.'/bootstrap/app.php';
        file_put_contents($bootstrap, '<?php throw new RuntimeException("Synthetic maintenance test failure.");');
        self::assertSame(72, $this->entry('application/json', false, true)->getExitCode());

        file_put_contents($bootstrap, <<<'ENTRY'
            <?php
            $app = require getenv('TEST_APP_ROOT').'/bootstrap/app.php';
            $app->make('events')->listen(Illuminate\Foundation\Http\Events\RequestHandled::class,
                static fn () => throw new RuntimeException('Synthetic maintenance test failure.'));
            return $app;
            ENTRY);
        $response = $this->entry('text/html', false, true);
        self::assertSame(72, $response->getExitCode());
        self::assertStringNotContainsString('<!DOCTYPE html>', $response->getOutput());
    }

    public function test_native_html_maintenance_remains_when_application_cannot_start(): void
    {
        self::assertSame(0, $this->runPhp(['artisan', 'down', '--render=errors::503', '--retry=27'])->getExitCode());
        foreach (['bootstrap/app.php', 'vendor/autoload.php'] as $file) {
            $target = $this->fixture.'/'.$file;
            $original = file_get_contents($target);
            file_put_contents($target, '<?php require __DIR__."/missing-companion.php";');
            $response = $this->entry('text/html', false);
            self::assertSame(0, $response->getExitCode());
            self::assertSame('503', file_get_contents($this->fixture.'/status'));
            self::assertStringStartsWith('<!DOCTYPE html>', $response->getOutput());
            self::assertFileDoesNotExist($this->fixture.'/response.json');
            file_put_contents($target, $original);
        }
        unlink($this->fixture.'/vendor/autoload.php');
        $missing = $this->entry('text/html', false);
        self::assertSame(0, $missing->getExitCode());
        self::assertStringStartsWith('<!DOCTYPE html>', $missing->getOutput());
        self::assertSame('503', file_get_contents($this->fixture.'/status'));
    }
}
