<?php

declare(strict_types=1);

namespace App\Support;

use Illuminate\Support\ServiceProvider;

abstract class ModuleServiceProvider extends ServiceProvider
{
    protected string $module;

    public function boot(): void
    {
        if (!$this->app instanceof \Illuminate\Foundation\Application) {
            throw new \LogicException('Laravel application is required.');
        }
        if ($this->app->routesAreCached()) {
            return;
        }
        foreach (['agent','backoffice','saas','iframe','provider','internal'] as $surface) {
            $path = app_path("Modules/{$this->module}/Http/Routes/{$surface}.php");
            if (is_file($path)) {
                $register = require base_path("routes/{$surface}.php");
                $register($path);
            }
        }
    }
}
