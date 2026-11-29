<?php

declare(strict_types=1);

namespace App\Kernel\Http;

use Closure;
use Illuminate\Foundation\Http\Middleware\PreventRequestsDuringMaintenance;
use Illuminate\Http\Request;

final class ApiMaintenance extends PreventRequestsDuringMaintenance
{
    /** @param Request $request */
    public function handle($request, Closure $next)
    {
        if ($request->expectsJson()) {
            return parent::handle($request, $next);
        }

        // Only maintenance presentation uses API negotiation. Native exclusion and
        // admission logic still see the request path and cookies.
        $maintenanceRequest = $request->duplicate();
        $maintenanceRequest->headers->set('Accept', 'application/json');
        return parent::handle($maintenanceRequest, static fn () => $next($request));
    }
}
