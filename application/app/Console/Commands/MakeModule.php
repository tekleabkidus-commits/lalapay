<?php

declare(strict_types=1);

namespace App\Console\Commands;

use Illuminate\Console\Command;
use Illuminate\Filesystem\Filesystem;

final class MakeModule extends Command
{
    protected $signature = 'make:module {name} {--output= : Explicit alternate module parent for isolated scaffold tests}';
    protected $description = 'Create the canonical empty module shape; registration requires an owner-reviewed inventory change';

    public function handle(Filesystem $files): int
    {
        $name = $this->argument('name');
        if (!is_string($name) || preg_match('/\A[A-Z][A-Za-z0-9]{1,63}\z/D', $name) !== 1) {
            $this->error('Module name must be a PascalCase identifier.');
            return self::FAILURE;
        }
        $parent = $this->option('output') ?? app_path('Modules');
        if (!is_string($parent) || $parent === '') {
            $this->error('Output must be a nonempty directory path.');
            return self::FAILURE;
        }
        $root = $parent.'/'.$name;
        if ($files->exists($root) || is_link($root)) {
            $this->error('Refusing to overwrite an existing module.');
            return self::FAILURE;
        }
        if (!$files->isDirectory($parent)) {
            $files->makeDirectory($parent, 0755, true, true);
        }
        $stage = $parent.'/.module-scaffold-'.bin2hex(random_bytes(12));
        if (!$files->makeDirectory($stage, 0755, false, true)) {
            $this->error('Module staging directory could not be created.');
            return self::FAILURE;
        }

        $stageOwner = lstat($stage);
        $published = false;
        try {
            $published = $this->writeScaffold($files, $stage, $name) && $this->publish($files, $stage, $root);
        } finally {
            if (!$published && $stageOwner !== false && $this->sameDirectory($stage, $stageOwner)) {
                $files->deleteDirectory($stage);
            }
        }
        if (!$published) {
            $this->error('The complete module could not be published.');
            return self::FAILURE;
        }
        $this->info('Created empty module; no routes, permissions or provider registration enabled.');
        return self::SUCCESS;
    }

    private function writeScaffold(Filesystem $files, string $root, string $name): bool
    {
        $folders = ['Http/Controllers','Http/Requests','Http/Resources','Http/Routes',
            'Application/Commands','Application/Queries','Application/Handlers','Application/DTOs',
            'Domain/Models','Domain/ValueObjects','Domain/Events','Domain/Rules',
            'Infrastructure/Eloquent','Infrastructure/Repositories','Infrastructure/Adapters','Infrastructure/Jobs','Providers'];
        foreach ($folders as $folder) {
            if (!$files->makeDirectory($root.'/'.$folder, 0755, true, true)
                || $files->put($root.'/'.$folder.'/.gitkeep', '') !== 0) {
                return false;
            }
        }
        $provider = "<?php\n\ndeclare(strict_types=1);\n\nnamespace App\\Modules\\{$name}\\Providers;\n\nuse App\\Support\\ModuleServiceProvider;\n\nfinal class {$name}ServiceProvider extends ModuleServiceProvider\n{\n    protected string \$module = '{$name}';\n}\n";
        $readme = "# {$name}\n\nEmpty canonical skeleton. No business implementation. Add only through the normative inventory/graph owner review; register its provider explicitly after approval.\n";
        return $files->put($root.'/Providers/'.$name.'ServiceProvider.php', $provider) === strlen($provider)
            && $files->put($root.'/README.md', $readme) === strlen($readme);
    }

    private function publish(Filesystem $files, string $stage, string $root): bool
    {
        if (PHP_OS_FAMILY === 'Windows') {
            // Windows directory rename itself refuses an existing destination.
            return $this->moveIfVacant($files, $stage, $root);
        }
        // POSIX rename may replace an empty directory. Serialize the final check
        // and rename among scaffold commands without exposing an empty module.
        $lock = @fopen(dirname($root), 'rb');
        if ($lock === false) { return false; }
        try {
            return flock($lock, LOCK_EX) && $this->moveIfVacant($files, $stage, $root);
        } finally {
            fclose($lock);
        }
    }

    private function moveIfVacant(Filesystem $files, string $stage, string $root): bool
    {
        clearstatcache(true, $root);
        return !$files->exists($root) && !is_link($root) && $files->moveDirectory($stage, $root);
    }

    /** @param array<string|int,int> $owner */
    private function sameDirectory(string $path, array $owner): bool
    {
        clearstatcache(true, $path);
        $current = @lstat($path);
        return $current !== false && $current['dev'] === $owner['dev'] && $current['ino'] === $owner['ino'];
    }
}
