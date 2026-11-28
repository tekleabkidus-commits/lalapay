<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use App\Kernel\Diagnostics\DiagnosticCause;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Foundation\Exceptions\Handler;
use Illuminate\Http\JsonResponse;
use Illuminate\Http\Request;
use Psr\Log\LoggerInterface;
use Throwable;

/** Terminal boundary: never calls Throwable render/report/context hooks or reads raw messages. */
final class SafeExceptionHandler extends Handler
{
    public function report(Throwable $e): void
    {
        $request = $this->container->bound('request') ? $this->container->make('request') : null;
        $id = $request instanceof Request ? CorrelationId::forRequest($request) : CorrelationId::mint();
        $code = (new ProblemMapper())->code($e);
        $this->container->make(LoggerInterface::class)->log($code->status() >= 500 ? 'error' : 'warning',
            'application.error', ['diagnostic' => DiagnosticContext::failure($id, $code, DiagnosticCause::fromThrowable($e),
                $this->container->make(TenantContext::class)->currentOrNull())]);
    }

    /** @param Request $request */
    public function render($request, Throwable $e): JsonResponse
    {
        return (new ProblemMapper())->render($request, $e);
    }

    public function renderForConsole($output, Throwable $e): void
    {
        $cause = DiagnosticCause::fromThrowable($e);
        $label = $cause === DiagnosticCause::Unclassified ? (new ProblemMapper())->code($e)->value : 'Secret configuration/access failure';
        $output->writeln('<error>' . $label . ': diagnostic details redacted.</error>');
    }
}
