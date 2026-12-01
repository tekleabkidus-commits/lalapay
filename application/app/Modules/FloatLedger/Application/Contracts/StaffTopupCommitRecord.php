<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;

/**
 * Projection of a primary readback by permanent reference, separate from a proposed write set.
 * The eventual owner reader must bind the UUID to its posted ledger row and verify the paired
 * audit/outbox identities and payloads for that row before supplying verified side-effect evidence.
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
