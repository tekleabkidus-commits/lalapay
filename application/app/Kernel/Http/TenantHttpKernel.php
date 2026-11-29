<?php

declare(strict_types=1);

namespace App\Kernel\Http;

use App\Kernel\Correlation\RequestCorrelationScope;
use Illuminate\Foundation\Http\Kernel;
use Illuminate\Http\Request;
use Throwable;

final class TenantHttpKernel extends Kernel
{
    public function handle($request)
    {
        RequestCorrelationScope::begin($request);
        try {
            return parent::handle($request);
        } catch (Throwable $error) {
            // A failed handler or RequestHandled listener can leave no response to terminate.
            self::releaseRequestScope($request);
            throw $error;
        }
    }

    public function terminate($request, $response)
    {
        try {
            parent::terminate($request, $response);
        } finally {
            // Keep attribution through terminable middleware and lifecycle observers.
            self::releaseRequestScope($request);
        }
    }

    public static function releaseRequestScope(Request $request): void
    {
        RequestCorrelationScope::finish($request);
        RequestTenantScope::release($request);
    }
}
