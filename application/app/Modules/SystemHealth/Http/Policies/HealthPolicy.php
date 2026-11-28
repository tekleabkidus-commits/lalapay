<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Http\Policies;

use Illuminate\Contracts\Auth\Authenticatable;
use Illuminate\Http\Request;

final readonly class HealthPolicy
{
    public function __construct(private Request $request) {}

    public function view(?Authenticatable $user = null): bool
    {
        return $this->request->attributes->get('ops_authorized') === true;
    }
}
