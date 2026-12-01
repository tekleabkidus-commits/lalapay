<?php

declare(strict_types=1);

namespace App\Modules\Limits\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use App\Modules\Tenancy\Application\Contracts\HistoricalDay;
use DateTimeImmutable;
use DomainException;

/** domains/24 §5.2. Proposes amount attribution only; assignment count remains unchanged. */
final readonly class DepositCapAdjustment
{
    private function __construct(
        public HistoricalDay $assignmentWindow,
        public Money $assignmentAmount,
        public ?HistoricalDay $increaseWindow,
        public Money $increaseAmount,
    ) {}

    public static function forConfirmation(
        HistoricalDay $assignmentWindow,
        DateTimeImmutable $assignmentAt,
        Money $assigned,
        HistoricalDay $confirmationWindow,
        DateTimeImmutable $confirmationAt,
        Money $confirmed,
    ): self {
        if ($assignmentWindow->tenantId()->value !== $confirmationWindow->tenantId()->value
            || $assignmentAt < $assignmentWindow->startsAt() || $assignmentAt >= $assignmentWindow->endsAt()
            || $confirmationAt < $assignmentAt
            || $confirmationAt < $confirmationWindow->startsAt() || $confirmationAt >= $confirmationWindow->endsAt()) {
            throw new DomainException('Confirmation requires matching historical tenant windows.');
        }
        if ($confirmationWindow->startsAt() < $assignmentWindow->endsAt() && !$assignmentWindow->sameWindow($confirmationWindow)) {
            throw new DomainException('Overlapping deposit cap windows disagree.');
        }
        if (!$assigned->currency()->isEnabled() || !$assigned->isPositive() || !$confirmed->isPositive()) {
            throw new DomainException('Amounts for agent deposit cap attribution must be positive.');
        }

        $delta = $confirmed->subtract($assigned);
        $increased = $delta->isPositive();
        return new self(
            $assignmentWindow,
            $delta->toMinor() < 0 ? $confirmed : $assigned,
            $increased ? $confirmationWindow : null,
            $increased ? $delta : Money::ofMinor(0, $assigned->currency()),
        );
    }

    /** Use the remaining headroom resolved under the owner's deciding locks. */
    public function increaseFits(Money $headroom): bool
    {
        $fits = $headroom->compareTo($this->increaseAmount) >= 0;

        return $this->increaseWindow === null || $fits;
    }
}
