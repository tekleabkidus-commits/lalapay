<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use App\Modules\ProviderIntegrations\Domain\ValueObjects\JournalAttempt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus as Status;
use DateTimeImmutable;

final readonly class JournalFinality
{
    public function __construct(public JournalAttempt $attempt, public bool $matchesResourceFinalityRef) {}

    public function lastAttemptAt(): ?DateTimeImmutable
    {
        return $this->attempt->lastAttemptAt;
    }

    public function isSuccessful(): bool { return $this->attempt->status === Status::Success; }
    public function succeededBy(\DateTimeImmutable $finalized): bool
    {
        return $this->isSuccessful() && $this->attempt->lastAttemptAt !== null && $this->attempt->lastAttemptAt <= $finalized;
    }
    public function isFailed(): bool { return $this->attempt->status === Status::Failed; }
    public function isUnattempted(): bool { return $this->attempt->status === Status::Pending; }
    public function isAmbiguous(): bool { return $this->attempt->status === Status::Ambiguous; }
}
