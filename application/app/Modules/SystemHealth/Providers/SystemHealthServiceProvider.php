<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Providers;

use App\Support\ModuleServiceProvider;

final class SystemHealthServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'SystemHealth';
}
