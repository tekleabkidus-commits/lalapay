<?php

declare(strict_types=1);

namespace App\Kernel\Jobs;

use Throwable;

/** Optional terminal failure callback for a tenant job reconstructed by Laravel. */
interface HandlesTenantJobFailure
{
    public function handleTenantFailure(?Throwable $exception): void;
}
