<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialEventTime;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;

/** Inputs for the existing bounded arithmetic preview, without admission authority. */
final readonly class StaffTopupPreviewFacts
{
    public function __construct(
        public StaffTopupAuditContext $audit,
        public AccountFloatSnapshot $account,
        public ?LedgerMovement $head,
        public FinancialEventTime $eventTime,
        public int $agentId,
        public string $agentStatus,
        public ?int $outstandingObligationCount,
    ) {}
}
