<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Providers;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use App\Support\ModuleServiceProvider;
use Illuminate\Contracts\Events\Dispatcher;
use Illuminate\Foundation\Http\Events\RequestHandled;
use Psr\Log\LoggerInterface;
use Throwable;

final class SystemHealthServiceProvider extends ModuleServiceProvider
{
    protected string $module = 'SystemHealth';

    public function boot(): void
    {
        parent::boot();
        $this->app->make(Dispatcher::class)->listen(RequestHandled::class, function (RequestHandled $event): void {
            $request = $event->request;
            // Maintenance can answer before route matching. Count only actual reads of this path.
            if (!in_array($request->getRealMethod(), ['GET', 'HEAD'], true) || !$request->is('internal/health')) {
                return;
            }
            $diagnostic = DiagnosticContext::healthResponse(CorrelationId::forRequest($request), $event->response->getStatusCode());
            try {
                $this->app->make(LoggerInterface::class)->info($diagnostic->event->value, ['diagnostic' => $diagnostic]);
            } catch (Throwable) {
                // Preserve the handled response. A subscriber can fail after the sink wrote the delta,
                // so retrying here could count the same response twice.
            }
        });
    }
}
