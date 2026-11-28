<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Providers;

use App\Support\ModuleServiceProvider;

final class IdempotencyServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'Idempotency';
}
