<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;

final readonly class PendingCallbackReceipt
{
    public function __construct(
        public TenantId $tenant,
        public int $integrationId,
        public int $inboxId,
        public string $eventReference,
        public string $eventType,
        public string $bodyDigest,
        public DateTimeImmutable $receivedAt,
    ) {}

    public function matches(self $other): bool
    {
        return $this->tenant === $other->tenant && $this->integrationId === $other->integrationId
            && $this->inboxId === $other->inboxId && $this->eventReference === $other->eventReference
            && $this->eventType === $other->eventType && hash_equals($this->bodyDigest, $other->bodyDigest)
            && $this->receivedAt == $other->receivedAt;
    }
}
