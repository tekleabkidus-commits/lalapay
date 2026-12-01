<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use App\Kernel\Tenancy\TenantId;

/** Public identity facts needed to match a resource to a provider-owned, immutable journal intent. */
interface JournalIntent
{
    public function tenantBinding(): TenantId;

    public function integration(): int;

    public function isPlayerCredit(): bool;

    public function isWithdrawalConfirmation(): bool;

    public function sharesIdempotencyKey(self $other): bool;

    public function hasTransactionReference(string $reference): bool;
}
