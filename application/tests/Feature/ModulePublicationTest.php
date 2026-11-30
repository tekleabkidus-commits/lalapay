<?php

declare(strict_types=1);

namespace Tests\Feature;

use Illuminate\Filesystem\Filesystem;
use PHPUnit\Framework\Attributes\DataProvider;
use Symfony\Component\Process\Process;
use Tests\TestCase;

final class ModulePublicationTest extends TestCase
{
    private string $parent;

    protected function setUp(): void
    {
        parent::setUp();
        $this->parent = sys_get_temp_dir().'/module-publication-'.bin2hex(random_bytes(8));
        self::assertTrue(mkdir($this->parent, 0700));
    }

    protected function tearDown(): void
    {
        (new Filesystem())->deleteDirectory($this->parent);
        parent::tearDown();
    }

    private function arguments(): array
    {
        return ['name' => 'SampleModule', '--output' => $this->parent];
    }

    public static function failedWrites(): iterable
    {
        yield 'empty marker rejected' => ['marker'];
        yield 'short nonempty README' => ['short'];
        yield 'layer creation failed' => ['directory'];
    }

    #[DataProvider('failedWrites')]
    public function test_failed_io_leaves_no_module_and_a_normal_retry_succeeds(string $failure): void
    {
        $files = new class($failure) extends Filesystem {
            public function __construct(public string $failure) {}
            public function put($path, $contents, $lock = false)
            {
                if ($this->failure === 'marker' && str_ends_with($path, 'Application/Handlers/.gitkeep')) { return false; }
                if ($this->failure === 'short' && str_ends_with($path, '/README.md')) {
                    return parent::put($path, substr($contents, 0, 4), $lock);
                }
                return parent::put($path, $contents, $lock);
            }
            public function makeDirectory($path, $mode = 0755, $recursive = false, $force = false)
            {
                if ($this->failure === 'directory' && str_ends_with($path, '/Domain/Events')) { return false; }
                return parent::makeDirectory($path, $mode, $recursive, $force);
            }
        };
        $this->app->instance('files', $files);
        $this->artisan('make:module', $this->arguments())->assertFailed();
        self::assertSame(['.', '..'], scandir($this->parent));
        $files->failure = '';
        $this->artisan('make:module', $this->arguments())->assertSuccessful();
        self::assertFileExists($this->parent.'/SampleModule/Providers/SampleModuleServiceProvider.php');
        self::assertStringStartsWith('# SampleModule', file_get_contents($this->parent.'/SampleModule/README.md'));
    }

    public function test_a_throwing_write_discards_staging_without_hiding_the_exception(): void
    {
        $files = new class extends Filesystem {
            public ?\RuntimeException $failure = null;
            public function put($path, $contents, $lock = false)
            {
                if ($this->failure !== null && str_ends_with($path, '/README.md')) { throw $this->failure; }
                return parent::put($path, $contents, $lock);
            }
        };
        $files->failure = new \RuntimeException('Synthetic write failure.');
        $this->app->instance('files', $files);
        try {
            $this->app->make(\Illuminate\Contracts\Console\Kernel::class)->call('make:module', $this->arguments());
            self::fail('Expected the filesystem exception.');
        } catch (\RuntimeException $error) {
            self::assertSame($files->failure, $error);
        }
        self::assertSame(['.', '..'], scandir($this->parent));
        $files->failure = null;
        $this->artisan('make:module', $this->arguments())->assertSuccessful();
    }

    public function test_competing_artisan_call_publishes_once_without_an_incomplete_final_tree(): void
    {
        $files = new class extends Filesystem {
            public \Closure $beforeReadme;
            public function put($path, $contents, $lock = false)
            {
                if (str_ends_with($path, '/README.md')) { ($this->beforeReadme)(); }
                return parent::put($path, $contents, $lock);
            }
        };
        $files->beforeReadme = function (): void {
            self::assertDirectoryDoesNotExist($this->parent.'/SampleModule');
            $other = new Process([PHP_BINARY, 'artisan', 'make:module', 'SampleModule', '--output='.$this->parent],
                dirname(__DIR__, 2), ['APP_ENV' => 'ci']);
            $other->mustRun();
            file_put_contents($this->parent.'/SampleModule/README.md', 'Complete tree owned by the winning caller.');
        };
        $this->app->instance('files', $files);
        $this->artisan('make:module', $this->arguments())->assertFailed();
        self::assertSame(['.', '..', 'SampleModule'], scandir($this->parent));
        self::assertSame('Complete tree owned by the winning caller.', file_get_contents($this->parent.'/SampleModule/README.md'));
    }

    public function test_an_empty_target_created_while_staging_keeps_its_identity(): void
    {
        $target = $this->parent.'/SampleModule';
        $files = new class($target) extends Filesystem {
            public array $created = [];
            public function __construct(private string $target) {}
            public function put($path, $contents, $lock = false)
            {
                if (str_ends_with($path, '/README.md')) {
                    mkdir($this->target, 0700);
                    $this->created = lstat($this->target);
                }
                return parent::put($path, $contents, $lock);
            }
        };
        $this->app->instance('files', $files);
        $this->artisan('make:module', $this->arguments())->assertFailed();
        self::assertSame(['.', '..'], scandir($target));
        self::assertSame($files->created['ino'], lstat($target)['ino']);
        self::assertSame(['.', '..', 'SampleModule'], scandir($this->parent));
    }

    public static function failedPublications(): iterable
    {
        yield 'unclaimed name' => ['retry'];
        yield 'another caller added content' => ['populated'];
        yield 'different empty directory' => ['replacement'];
    }

    #[DataProvider('failedPublications')]
    public function test_failed_publication_preserves_foreign_work_and_removes_only_owned_output(string $mode): void
    {
        $files = new class($mode) extends Filesystem {
            public function __construct(public string $mode) {}
            public function moveDirectory($from, $to, $overwrite = false)
            {
                TestCase::assertDirectoryDoesNotExist($to);
                if (PHP_OS_FAMILY !== 'Windows') {
                    $probe = fopen(dirname($to), 'rb');
                    try { TestCase::assertFalse(flock($probe, LOCK_EX | LOCK_NB)); }
                    finally { fclose($probe); }
                }
                if ($this->mode === 'success') { return parent::moveDirectory($from, $to, $overwrite); }
                if ($this->mode === 'replacement' || $this->mode === 'populated') { mkdir($to, 0700); }
                if ($this->mode === 'populated') { file_put_contents($to.'/private-note', 'keep'); }
                return false;
            }
        };
        $this->app->instance('files', $files);
        $this->artisan('make:module', $this->arguments())->assertFailed();
        $target = $this->parent.'/SampleModule';
        self::assertSame([], glob($this->parent.'/.module-scaffold-*'));
        if ($mode === 'retry') {
            self::assertDirectoryDoesNotExist($target);
            $files->mode = 'success';
            $this->artisan('make:module', $this->arguments())->assertSuccessful();
        } elseif ($mode === 'replacement') {
            self::assertSame(['.', '..'], scandir($target));
        } else {
            self::assertSame('keep', file_get_contents($target.'/private-note'));
        }
    }

    public function test_an_existing_empty_directory_is_preserved(): void
    {
        $target = $this->parent.'/SampleModule';
        self::assertTrue(mkdir($target, 0700));
        $before = lstat($target);
        $this->artisan('make:module', $this->arguments())->assertFailed();
        self::assertSame($before['ino'], lstat($target)['ino']);
        self::assertSame(['.', '..'], scandir($target));
    }
}
