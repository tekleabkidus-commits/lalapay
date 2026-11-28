<?php

declare(strict_types=1);

namespace App\Support;

use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

final class SurfaceDisabled
{
    public function handle(Request $request, Closure $next): Response
    {
        abort(503);
    }
}
