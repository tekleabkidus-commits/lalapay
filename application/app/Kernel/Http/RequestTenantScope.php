<?php

declare(strict_types=1);

namespace App\Kernel\Http;

use App\Kernel\Tenancy\TenantContext;
use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

/** Holds the request's execution context through response sending and termination. */
final class RequestTenantScope
{
    private ?TenantContext $context;

    public function __construct(TenantContext $context) { $this->context = $context; }

    public function handle(Request $request, Closure $next): Response
    {
        // Each invocation owns one marker. Laravel request copies share that marker.
        $request->attributes->set(self::class, clone $this);
        return $next($request);
    }

    public static function context(Request $request): ?TenantContext
    {
        $scope = $request->attributes->get(self::class);
        return $scope instanceof self ? $scope->context : null;
    }

    public static function release(Request $request): void
    {
        $scope = $request->attributes->get(self::class);
        if ($scope instanceof self) {
            $scope->context?->clear();
            $scope->context = null;
        }
        $request->attributes->remove(self::class);
    }
}
