<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Models;

use App\Kernel\Tenancy\TenantId;

/** Current tenant configuration for a catalog method; existing payment snapshots have their own history. */
final readonly class AdoptedPaymentMethod
{
    public function __construct(
        public TenantId $tenant,
        public int $id,
        public string $catalogCode,
        public bool $depositEnabled,
        public bool $withdrawalEnabled,
        public bool $maintenance,
    ) {}
}
