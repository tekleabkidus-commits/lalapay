<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;

/**
 * Projection of a primary readback by permanent reference, separate from a proposed write set.
 * The effect reader must independently verify the private audit and paired outbox rows.
 */
final readonly class StaffTopupCommitRecord
{
    public function __construct(
        public StaffTopupIntent $intent,
        public LedgerMovement $postedEntry,
        public ?LedgerMovement $priorEntry,
        public bool $auditAndOutboxVerified,
    ) {}
}
