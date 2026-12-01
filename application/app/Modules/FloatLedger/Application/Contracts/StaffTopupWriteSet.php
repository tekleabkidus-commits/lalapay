<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialEventTime;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;

/** Proposed atomic Flow 17 facts. This is a projection and carries no write/admission authority. */
final readonly class StaffTopupWriteSet
{
    public const PERMISSION = 'agents.topup_balance';
    public const OUTBOX_EVENT = 'agent.float_changed';

    public function __construct(
        public StaffTopupIntent $intent,
        public StaffTopupAuditContext $audit,
        public FinancialEventTime $eventTime,
        public LedgerMovement $append,
        public AccountFloatSnapshot $before,
        public AccountFloatSnapshot $after,
    ) {}
}
