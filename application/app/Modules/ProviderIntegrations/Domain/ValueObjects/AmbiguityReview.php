<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use InvalidArgumentException;

/** Possible next recovery review for an AMBIGUOUS operation; no dispatch or state transition. */
enum AmbiguityReview
{
    case LookupOriginal;
    case ConsiderSameKeyRetry;
    case EscalateForVerification;

    public static function forAttempt(
        JournalAttempt $attempt, bool $lookupStillAvailable, bool $withinRecoveryBudget,
        ?ProviderIdempotency $verifiedIdempotencyForOperation, bool $insideCertifiedEmulationWindow,
    ): self {
        if ($attempt->status !== ProviderJournalStatus::Ambiguous) {
            throw new InvalidArgumentException('Only an ambiguous journal operation enters this ladder.');
        }
        if (!$withinRecoveryBudget) {
            return self::EscalateForVerification;
        }
        if ($lookupStillAvailable) {
            return self::LookupOriginal;
        }
        if ($verifiedIdempotencyForOperation === ProviderIdempotency::Native
            || ($verifiedIdempotencyForOperation === ProviderIdempotency::Emulated && $insideCertifiedEmulationWindow)) {
            return self::ConsiderSameKeyRetry;
        }
        return self::EscalateForVerification;
    }
}
