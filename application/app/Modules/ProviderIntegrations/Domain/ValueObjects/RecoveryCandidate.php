<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;

/** A scheduling observation. A later worker must recheck persisted intent and journal CAS before acting. */
final readonly class RecoveryCandidate
{
    public function __construct(public TenantId $tenant, public int $integrationId, public FinancialAdapterMethod $method,
        public int $journalId, public JournalAttempt $attempt, public DateTimeImmutable $createdAt) {}
}
