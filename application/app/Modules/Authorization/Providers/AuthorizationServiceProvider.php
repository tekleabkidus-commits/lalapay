<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Providers;

use App\Support\ModuleServiceProvider;

final class AuthorizationServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'Authorization';
}
