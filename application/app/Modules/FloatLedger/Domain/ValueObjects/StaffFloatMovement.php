<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Manual staff amounts in Flows 17–20. The projection has no posting authority. */
final readonly class StaffFloatMovement
{
    public Money $signedAmount;

    public function __construct(
        public LedgerEntryType $type,
        Money $magnitude,
        public string $reason,
        public ?string $evidenceReference = null,
        public ?string $commissionPeriodReference = null,
    ) {
        if (!$magnitude->currency()->isEnabled() || !$magnitude->isPositive() || trim($reason) === '') {
            throw new DomainException('A staff movement requires a positive enabled-currency amount and a reason.');
        }
        if (in_array($type, [LedgerEntryType::AdjustmentCredit, LedgerEntryType::AdjustmentDebit], true)
            && trim($evidenceReference ?? '') === '') {
            throw new DomainException('A corrective adjustment requires evidence.');
        }
        if ($type === LedgerEntryType::CommissionCredit && trim($commissionPeriodReference ?? '') === '') {
            throw new DomainException('A commission requires a calculation period reference.');
        }
        $this->signedAmount = match ($type) {
            LedgerEntryType::AdminTopup, LedgerEntryType::CommissionCredit, LedgerEntryType::AdjustmentCredit => $magnitude,
            LedgerEntryType::AdminDeduction, LedgerEntryType::AdjustmentDebit => $magnitude->negate(),
            default => throw new DomainException('Entry type is outside manual staff funding and adjustments.'),
        };
    }

    public function project(AccountFloatSnapshot $current): AccountFloatSnapshot
    {
        return $current->projectedBalance($this->signedAmount);
    }
}
