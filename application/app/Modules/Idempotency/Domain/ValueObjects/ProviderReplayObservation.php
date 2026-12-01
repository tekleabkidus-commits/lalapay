<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Domain\ValueObjects;

/** The credential-scoped response cache and permanent integration-scoped binding are independent facts. */
final readonly class ProviderReplayObservation
{
    public function __construct(
        public ProviderClaimState $claim,
        public ?int $recordedResponseStatus,
        public ?string $boundResourceType,
        public ?int $boundResourceId,
    ) {}
}
