<?php

declare(strict_types=1);

namespace App\Kernel\Http;

use App\Kernel\Tenancy\TenantContext;
use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

/** Holds the request's execution context through response sending and termination. */
final readonly class RequestTenantScope
{
    public function __construct(private TenantContext $context) {}

    public function handle(Request $request, Closure $next): Response
    {
        $request->attributes->set(self::class, $this);
        return $next($request);
    }

    public static function context(Request $request): ?TenantContext
    {
        $scope = $request->attributes->get(self::class);
        return $scope instanceof self ? $scope->context : null;
    }

    public static function release(Request $request): void
    {
        self::context($request)?->clear();
        $request->attributes->remove(self::class);
    }
}
