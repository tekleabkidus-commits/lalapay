<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use Illuminate\Http\JsonResponse;

/** Identifies the centrally rendered problem at the outer response boundary. */
final class ProblemResponse extends JsonResponse {}
