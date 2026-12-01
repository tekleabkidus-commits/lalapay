<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use DateTimeImmutable;

/** A successful initial hold and one matching, pinned follow-up operation. */
final readonly class WithdrawalJournalPath
{
    public function __construct(public int $holdId, public DateTimeImmutable $holdCreatedAt, public DateTimeImmutable $holdAttemptAt,
        public DateTimeImmutable $operationCreatedAt, public JournalFinality $operation, public bool $restoration,
        public ?DateTimeImmutable $priorFailureAt = null, public ?DateTimeImmutable $priorCreatedAt = null) {}
}
