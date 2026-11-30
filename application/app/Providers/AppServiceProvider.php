<?php

declare(strict_types=1);

namespace App\Providers;

use App\Kernel\Clock\Clock;
use App\Kernel\Clock\SystemClock;
use App\Kernel\Http\RequestTenantScope;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\SystemHealth\Http\Policies\HealthPolicy;
use Illuminate\Contracts\Foundation\Application;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\ServiceProvider;

final class AppServiceProvider extends ServiceProvider
{
    public function register(): void
    {
        $this->app->bind(Clock::class, SystemClock::class);
        $this->app->scoped(TenantContext::class, static function (Application $app): TenantContext {
            $request = $app->bound('request') ? $app->make('request') : null;
            return $request instanceof Request
                ? RequestTenantScope::context($request) ?? new TenantContext()
                : new TenantContext();
        });
    }
    public function boot(): void { Gate::define('view-system-health', [HealthPolicy::class, 'view']); }
}
