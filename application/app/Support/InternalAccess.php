<?php

declare(strict_types=1);

namespace App\Support;

use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

// E0.03 supplies the actual environment secret/network adapter. Until then deny.
final class InternalAccess
{
    public function handle(Request $request, Closure $next): Response { abort(403); }
}
