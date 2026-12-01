<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Arithmetic of a single ACTIVE exposure swap to a hard hold (backend/04 Flows 2–4). */
final readonly class ExposureConversion
{
    private function __construct(
        public Money $exposure,
        public Money $confirmed,
        public Money $released,
        public Money $additional,
    ) {}

    public static function between(Money $exposure, Money $confirmed): self
    {
        if (!$exposure->currency()->isEnabled()) {
            throw new DomainException('Float account currency is not enabled.');
        }
        if (!$exposure->isPositive() || !$confirmed->isPositive()) {
            throw new DomainException('Exposure and confirmed hold must be positive.');
        }

        $delta = $confirmed->subtract($exposure);
        $zero = Money::ofMinor(0, $exposure->currency());
        return new self(
            $exposure,
            $confirmed,
            $delta->toMinor() < 0 ? $delta->negate() : $zero,
            $delta->isPositive() ? $delta : $zero,
        );
    }

    /** Caller supplies this account's locked totals and matching, still-active deposit exposure. */
    public function fits(FloatBalance $balance): bool
    {
        if ($balance->activeExposure->compareTo($this->exposure) < 0) {
            throw new DomainException('Exposure exceeds the active exposure total.');
        }
        return $balance->available->compareTo($this->additional) >= 0;
    }
}
