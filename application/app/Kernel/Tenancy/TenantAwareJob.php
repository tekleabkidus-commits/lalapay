<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use App\Kernel\Jobs\PlatformJob;
use Closure;

final readonly class TenantAwareJob
{
    public function __construct(private TenantContext $context) {}

    /** @param Closure(PlatformJob): mixed $next */
    public function handle(PlatformJob $job, Closure $next): mixed
    {
        return $this->context->run($job->tenantId, static fn (): mixed => $next($job));
    }
}
