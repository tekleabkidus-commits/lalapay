<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Domain\ValueObjects;

use InvalidArgumentException;

/** The credential-scoped response cache and permanent integration-scoped binding are independent facts. */
final readonly class ProviderReplayObservation
{
    public function __construct(
        public ProviderClaimState $claim,
        public ?int $recordedResponseStatus,
        public ?string $boundResourceType,
        public ?int $boundResourceId,
    ) {}

    /** Inspect a resource-creating operation whose successful response requires the permanent intent binding. */
    public function reviewResourceCreation(string $resourceType, ?int $knownResourceId = null): ProviderReplayDisposition
    {
        if (!in_array($resourceType, ['checkout_session', 'deposit', 'withdrawal'], true) || ($knownResourceId !== null && $knownResourceId < 1)) {
            throw new InvalidArgumentException('Invalid expected provider resource binding.');
        }
        if ($this->claim === ProviderClaimState::PayloadMismatch || ($this->boundResourceId !== null
            && ($resourceType !== $this->boundResourceType || ($knownResourceId !== null && $knownResourceId !== $this->boundResourceId)))) {
            return ProviderReplayDisposition::ConflictingIntent;
        }
        if ($this->claim === ProviderClaimState::ResponseStatusRecorded) {
            if ($this->recordedResponseStatus !== null && $this->recordedResponseStatus < 300 && $this->boundResourceId === null) {
                return ProviderReplayDisposition::MissingPermanentBinding;
            }
            return ProviderReplayDisposition::TerminalResponseRecorded;
        }
        if ($this->boundResourceId !== null) {
            return ProviderReplayDisposition::RecoverRecordedResource;
        }
        return $this->claim === ProviderClaimState::InFlight
            ? ProviderReplayDisposition::AwaitClaimCompletion : ProviderReplayDisposition::NeedsClaimAndPermanentGuard;
    }
}
