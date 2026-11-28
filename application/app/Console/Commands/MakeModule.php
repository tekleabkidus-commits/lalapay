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
        if ($files->exists($root)) {
            $this->error('Refusing to overwrite an existing module.');
            return self::FAILURE;
        }
        $folders = ['Http/Controllers','Http/Requests','Http/Resources','Http/Routes',
            'Application/Commands','Application/Queries','Application/Handlers','Application/DTOs',
            'Domain/Models','Domain/ValueObjects','Domain/Events','Domain/Rules',
            'Infrastructure/Eloquent','Infrastructure/Repositories','Infrastructure/Adapters','Infrastructure/Jobs','Providers'];
        foreach ($folders as $folder) {
            $files->makeDirectory($root.'/'.$folder, 0755, true, true);
            $files->put($root.'/'.$folder.'/.gitkeep', '');
        }
        $provider = "<?php\n\ndeclare(strict_types=1);\n\nnamespace App\\Modules\\{$name}\\Providers;\n\nuse App\\Support\\ModuleServiceProvider;\n\nfinal class {$name}ServiceProvider extends ModuleServiceProvider\n{\n    protected string \$module = '{$name}';\n}\n";
        $files->put($root.'/Providers/'.$name.'ServiceProvider.php', $provider);
        $files->put($root.'/README.md', "# {$name}\n\nEmpty canonical skeleton. No business implementation. Add only through the normative inventory/graph owner review; register its provider explicitly after approval.\n");
        $this->info('Created empty module; no routes, permissions or provider registration enabled.');
        return self::SUCCESS;
    }
}
