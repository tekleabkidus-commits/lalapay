<?php

declare(strict_types=1);

namespace App\Kernel\Correlation;

use Illuminate\Contracts\Container\Container;
use Illuminate\Http\Request;

/** Request copies passed through middleware share the lifetime of their HTTP execution. */
final class RequestCorrelationScope
{
    private bool $finished = false;

    public static function begin(Request $request): void
    {
        if ($request->attributes->get(self::class) instanceof self) {
            // A reused request or a duplicate starts a separate HTTP execution.
            $request->attributes->remove(CorrelationId::class);
            $request->attributes->remove('correlation_id');
        }
        $request->attributes->set(self::class, new self());
        // Laravel can duplicate the request as soon as it rebinds it in the container.
        CorrelationId::forRequest($request);
    }

    public static function finish(Request $request): void
    {
        $scope = $request->attributes->get(self::class);
        if ($scope instanceof self) {
            $scope->finished = true;
        }
    }

    public static function current(Container $container): ?CorrelationId
    {
        $request = self::activeRequest($container);
        return $request === null ? null : CorrelationId::forRequest($request);
    }

    public static function activeRequest(Container $container): ?Request
    {
        $request = $container->bound('request') ? $container->make('request') : null;
        if (!$request instanceof Request) { return null; }
        $scope = $request->attributes->get(self::class);
        if ($scope instanceof self && $scope->finished) { return null; }
        return $request;
    }
}
