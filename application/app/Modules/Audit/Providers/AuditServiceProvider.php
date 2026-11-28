<?php

declare(strict_types=1);

namespace App\Modules\Audit\Providers;

use App\Support\ModuleServiceProvider;

final class AuditServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'Audit';
}
