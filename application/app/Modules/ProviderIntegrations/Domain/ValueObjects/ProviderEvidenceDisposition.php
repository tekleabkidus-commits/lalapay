<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

/** Evidence review outcomes, distinct from durable provider_operations.status values. */
enum ProviderEvidenceDisposition
{
    case Inconclusive;
    case SuccessEvidence;
    case DefinitiveFailureEvidence;
    case ConflictingFinality;
    case InconsistentProviderReference;
}
