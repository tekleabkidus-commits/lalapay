<?php

declare(strict_types=1);

namespace App\Modules\FeatureToggles\Providers;

use App\Support\ModuleServiceProvider;

final class FeatureTogglesServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'FeatureToggles';
}
