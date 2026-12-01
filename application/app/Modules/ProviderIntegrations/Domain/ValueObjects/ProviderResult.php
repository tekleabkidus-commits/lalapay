<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use InvalidArgumentException;

/** An adapter observation, after matching the provider artifact to the persisted intent. */
final readonly class ProviderResult
{
    private function __construct(
        public ProviderOutcome $outcome,
        public ?string $providerReference,
        public ?string $failureCode,
    ) {}

    public static function success(string $providerReference): self
    {
        if (trim($providerReference) === '') {
            throw new InvalidArgumentException('Provider success requires a reference.');
        }
        return new self(ProviderOutcome::Success, $providerReference, null);
    }

    public static function definitiveFailure(string $code): self
    {
        if (trim($code) === '') {
            throw new InvalidArgumentException('Definitive failure requires a mapped provider code.');
        }
        return new self(ProviderOutcome::DefinitiveFailure, null, $code);
    }

    /** Includes transport loss, timeout, unclassifiable responses and received-only acknowledgements. */
    public static function ambiguous(): self
    {
        return new self(ProviderOutcome::Ambiguous, null, null);
    }

    /** The declaration must apply to the pinned integration/version and this operation (including refunds). */
    public static function fromNotFound(bool $certifiedLookupForOperation, ?StatusLookupVisibility $visibility): self
    {
        if ($certifiedLookupForOperation && $visibility === StatusLookupVisibility::AcceptedAndCompleted) {
            return self::definitiveFailure('NOT_FOUND');
        }
        return self::ambiguous();
    }
}
