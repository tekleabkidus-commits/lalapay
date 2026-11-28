<?php

declare(strict_types=1);

namespace App\Modules\Telegram\Providers;

use App\Support\ModuleServiceProvider;

final class TelegramServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'Telegram';
}
