<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Http\Controllers;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Http\SuccessResponse;
use App\Modules\SystemHealth\Application\Handlers\HealthQueryHandler;
use App\Modules\SystemHealth\Application\Queries\HealthQuery;
use App\Modules\SystemHealth\Http\Requests\HealthRequest;
use Illuminate\Http\JsonResponse;

final class HealthController
{
    public function __invoke(HealthRequest $request, HealthQueryHandler $handler): JsonResponse
    {
        $request->validated();
        $result = $handler->handle(new HealthQuery(CorrelationId::forRequest($request)));
        return new SuccessResponse($result);
    }
}
