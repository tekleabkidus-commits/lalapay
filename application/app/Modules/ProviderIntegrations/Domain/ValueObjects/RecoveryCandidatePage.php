<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

final readonly class RecoveryCandidatePage
{
    /** @param list<RecoveryCandidate> $candidates */
    public function __construct(public array $candidates, public ?int $continueAfterJournalId) {}
}
