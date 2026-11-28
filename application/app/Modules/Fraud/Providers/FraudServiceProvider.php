<?php

declare(strict_types=1);

namespace App\Modules\Fraud\Providers;

use App\Support\ModuleServiceProvider;

final class FraudServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'Fraud';
}
