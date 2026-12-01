<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\Rules;

use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderEvidenceDisposition;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderFinalityEvidence;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderOutcome;
use InvalidArgumentException;

/** Review a single operation's normalized, authenticated evidence without resolving its journal or financial state. */
final class ProviderFinalityReview
{
    /** @param iterable<ProviderFinalityEvidence> $evidence */
    public static function assess(FinancialProviderIntent $expected, iterable $evidence): ProviderEvidenceDisposition
    {
        $successReference = null;
        $inconsistentReference = false;
        $failureSeen = false;
        foreach ($evidence as $item) {
            if (!$expected->sameIntentAs($item->intent)) {
                throw new InvalidArgumentException('Evidence does not match the bound provider intent.');
            }
            if ($item->result->outcome === ProviderOutcome::DefinitiveFailure) {
                $failureSeen = true;
            }
            if ($item->result->outcome === ProviderOutcome::Success) {
                $reference = $item->result->providerReference;
                if ($successReference !== null && $reference !== $successReference) {
                    $inconsistentReference = true;
                }
                $successReference = $reference;
            }
        }

        return match (true) {
            $successReference !== null && $failureSeen => ProviderEvidenceDisposition::ConflictingFinality,
            $inconsistentReference => ProviderEvidenceDisposition::InconsistentProviderReference,
            $successReference !== null => ProviderEvidenceDisposition::SuccessEvidence,
            $failureSeen => ProviderEvidenceDisposition::DefinitiveFailureEvidence,
            default => ProviderEvidenceDisposition::Inconclusive,
        };
    }
}
