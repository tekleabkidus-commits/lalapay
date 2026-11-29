<?php

declare(strict_types=1);

namespace App\Kernel\Correlation;

use App\Kernel\Errors\ProblemMapper;
use App\Kernel\Errors\ProblemResponse;
use App\Kernel\Http\SuccessResponse;
use Illuminate\Contracts\Debug\ExceptionHandler;
use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\HttpKernel\Exception\HttpException;

final class CorrelationMiddleware
{
    public function __construct(private readonly ExceptionHandler $exceptions) {}

    public function handle(Request $request, Closure $next): Response
    {
        $id = CorrelationId::forRequest($request);
        $response = $next($request);
        // Router::run catches HttpResponseException before the exception handler.
        // Only the owned DTO success and central problem contracts cross this edge.
        if (!($response instanceof SuccessResponse) && !($response instanceof ProblemResponse)) {
            $retryAfter = $response->headers->all('Retry-After');
            $error = new HttpException($response->getStatusCode(), '', null,
                count($retryAfter) === 1 ? ['Retry-After' => $retryAfter[0]] : []);
            $this->exceptions->report($error);
            $response = (new ProblemMapper())->render($request, $error);
        }
        $response->headers->set('X-Correlation-Id', $id->value);
        return $response;
    }
}
