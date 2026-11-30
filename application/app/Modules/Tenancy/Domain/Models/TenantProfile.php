<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Models;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\ValueObjects\TenantStatus;

final readonly class TenantProfile
{
    public function __construct(
        public TenantId $id,
        public string $publicRef,
        public string $name,
        public TenantStatus $status,
        public string $operatingCurrency,
    ) {}
}
