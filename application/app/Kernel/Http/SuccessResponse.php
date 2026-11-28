<?php

declare(strict_types=1);

namespace App\Kernel\Http;

use Illuminate\Http\JsonResponse;

/** Current foundation success contract. Other transport/status contracts remain unavailable. */
final class SuccessResponse extends JsonResponse
{
    public function __construct(ResponseData $data)
    {
        parent::__construct($data->toResponseData(), 200);
    }
}
