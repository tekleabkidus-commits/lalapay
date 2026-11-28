<?php

declare(strict_types=1);

namespace Tests\Feature;

use Tests\TestCase;

final class ModuleScaffoldTest extends TestCase
{
    public function test_inventory_providers_and_every_required_layer_exist(): void
    {
        $inventory = json_decode(file_get_contents(base_path('architecture/modules.json')), true, 512, JSON_THROW_ON_ERROR);
        $this->assertCount(36, $inventory['modules']);
        foreach ($inventory['modules'] as $name) {
            $provider = "App\\Modules\\{$name}\\Providers\\{$name}ServiceProvider";
            $this->assertNotNull($this->app->getProvider($provider));
            foreach (['Http/Controllers','Http/Requests','Http/Resources','Http/Routes',
                'Application/Commands','Application/Queries','Application/Handlers','Application/DTOs',
                'Domain/Models','Domain/ValueObjects','Domain/Events','Domain/Rules',
                'Infrastructure/Eloquent','Infrastructure/Repositories','Infrastructure/Adapters','Infrastructure/Jobs'] as $folder) {
                $this->assertDirectoryExists(app_path("Modules/{$name}/{$folder}"));
            }
        }
    }

    public function test_scaffold_preserves_existing_modules_and_generates_required_shape(): void
    {
        $root = sys_get_temp_dir().'/e0-module-'.bin2hex(random_bytes(6));
        $this->artisan('make:module', ['name'=>'ProbeModule','--output'=>$root])->assertSuccessful();
        $this->assertFileExists($root.'/ProbeModule/Infrastructure/Repositories/.gitkeep');
        $provider = $root.'/ProbeModule/Providers/ProbeModuleServiceProvider.php';
        $before = hash_file('sha256',$provider);
        $this->artisan('make:module', ['name'=>'ProbeModule','--output'=>$root])->assertFailed();
        $this->assertSame($before, hash_file('sha256',$provider));
        $this->artisan('make:module', ['name'=>'../Escape','--output'=>$root])->assertFailed();
    }
}
