<?php

declare(strict_types=1);

use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Http\Request;

$application = Application::configure(basePath: dirname(__DIR__))
    ->withRouting(using: static function (): void {})
    ->withMiddleware(static function (Middleware $middleware): void {
        $middleware->replace(Illuminate\Foundation\Http\Middleware\PreventRequestsDuringMaintenance::class, App\Kernel\Http\ApiMaintenance::class);
        $middleware->prepend([App\Kernel\Http\RequestTenantScope::class, App\Kernel\Correlation\CorrelationMiddleware::class]);
        $middleware->alias([
            'correlation' => App\Kernel\Correlation\CorrelationMiddleware::class,
            'internal-access' => App\Support\InternalAccess::class,
            'surface-disabled' => App\Support\SurfaceDisabled::class,
        ]);
    })
    ->withExceptions(static function (Exceptions $exceptions): void {
        $exceptions->shouldRenderJsonWhen(static fn (Request $request): bool => true);
    })->create();

// Framework defaults read raw APP_KEY/DB/AWS/queue secrets into cached config.
// Only explicitly owned reference-based application configuration is admitted.
$application->dontMergeFrameworkConfiguration();
$application->afterBootstrapping(
    Illuminate\Foundation\Bootstrap\LoadConfiguration::class,
    App\Kernel\Secrets\EnvironmentPlaneAdmission::check(...),
);
App\Kernel\Secrets\CloudConfigurationAdmission::register($application);

$application->singleton(Illuminate\Contracts\Http\Kernel::class, App\Kernel\Http\TenantHttpKernel::class);
$application->singleton(Illuminate\Contracts\Debug\ExceptionHandler::class, App\Kernel\Errors\SafeExceptionHandler::class);
$application->singleton('log', static fn (Application $app): App\Kernel\Diagnostics\SafeLogManager => new App\Kernel\Diagnostics\SafeLogManager($app));

return $application;
