<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use App\Modules\ProviderIntegrations\Domain\ValueObjects\JournalAttempt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus as Status;

final readonly class JournalFinality
{
    public function __construct(public JournalAttempt $attempt, public bool $matchesResourceFinalityRef) {}

    public function isSuccessful(): bool { return $this->attempt->status === Status::Success; }
    public function isFailed(): bool { return $this->attempt->status === Status::Failed; }
    public function isUnattempted(): bool { return $this->attempt->status === Status::Pending; }
    public function isAmbiguous(): bool { return $this->attempt->status === Status::Ambiguous; }
}
