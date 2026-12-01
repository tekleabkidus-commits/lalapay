<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;

/** Transport facts for binding an inbox observation. No body, key or signature is retained. */
final readonly class VerifiedCallbackBody
{
    public function __construct(
        public TenantId $tenant,
        public int $integrationId,
        public string $bodyDigest,
        public DateTimeImmutable $signedAt,
    ) {}
}
