<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;
use DateTimeImmutable;

/** Immutable ledger evidence only. Bank reference, audit and outbox require their own evidence. */
final readonly class StaffTopupLedgerReceipt
{
    public function __construct(
        public StaffOperationReference $reference,
        public int $entryId,
        public int $agentId,
        public int $staffId,
        public string $reason,
        public string $correlation,
        public DateTimeImmutable $postedAt,
        public LedgerMovement $entry,
        public ?LedgerMovement $previous,
    ) {}
}
