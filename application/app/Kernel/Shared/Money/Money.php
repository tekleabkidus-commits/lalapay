<?php

declare(strict_types=1);

namespace App\Kernel\Shared\Money;

use DomainException;
use InvalidArgumentException;
use JsonSerializable;
use OverflowException;

/** Immutable signed money, with the NUMERIC(18,2) storage boundary from database/02 §3.4. */
final readonly class Money implements JsonSerializable
{
    private const COLUMN_SCALE = 2;
    private const MAX_INTEGER_DIGITS = 16;

    /** @param numeric-string $amount */
    private function __construct(private string $amount, private Currency $currency) {}

    /** Internal decimal input may omit trailing fractional zeros. */
    public static function of(mixed $amount, Currency $currency): self
    {
        if (!is_string($amount) || !is_numeric($amount) || preg_match('/\A-?[0-9]{1,16}(?:\.([0-9]+))?\z/', $amount, $parts) !== 1
            || strlen($parts[1] ?? '') > $currency->minorUnits()) {
            throw new InvalidArgumentException('Invalid decimal money amount or scale.');
        }

        return self::normalized($amount, $currency);
    }

    public static function ofMinor(mixed $minor, Currency $currency): self
    {
        if (!is_int($minor)) {
            throw new InvalidArgumentException('Minor units must be an integer.');
        }

        return self::fromMinorDigits((string) $minor, $currency);
    }

    /** @param numeric-string $minor */
    private static function fromMinorDigits(string $minor, Currency $currency): self
    {
        $scale = $currency->minorUnits();
        return self::normalized(bcdiv($minor, '1'.str_repeat('0', $scale), $scale), $currency);
    }

    /** Input is the decoded money object. The enclosing request validates any operation-specific sign rule. */
    public static function fromWire(mixed $wire): self
    {
        if (!is_array($wire) || !is_string($wire['currency'] ?? null) || !is_string($wire['amount'] ?? null)) {
            throw new InvalidArgumentException('Expected amount and currency strings.');
        }

        $currency = Currency::tryFrom($wire['currency']);
        if ($currency === null || !$currency->isEnabled()) {
            throw new InvalidArgumentException('Currency is not enabled.');
        }

        $fraction = explode('.', $wire['amount'], 2)[1] ?? '';
        if (strlen($fraction) !== $currency->minorUnits()) {
            throw new InvalidArgumentException('Wire amount requires the exact currency scale.');
        }

        return self::of($wire['amount'], $currency);
    }

    /** @param numeric-string $amount Exact arithmetic at currency scale, or validated decimal input. */
    private static function normalized(string $amount, Currency $currency): self
    {
        $scale = $currency->minorUnits();
        if ($scale > self::COLUMN_SCALE) {
            throw new DomainException('Currency minor units exceed the financial column scale.');
        }

        $canonical = bcadd($amount, '0', $scale);
        $integer = explode('.', $canonical, 2)[0];
        if (strlen(ltrim($integer, '-')) > self::MAX_INTEGER_DIGITS) {
            throw new OverflowException('Amount exceeds the financial column precision.');
        }

        return new self($canonical, $currency);
    }

    public function add(self $other): self
    {
        $this->assertSameCurrency($other);
        return self::normalized(bcadd($this->amount, $other->amount, $this->currency->minorUnits()), $this->currency);
    }

    public function subtract(self $other): self
    {
        $this->assertSameCurrency($other);
        return self::normalized(bcsub($this->amount, $other->amount, $this->currency->minorUnits()), $this->currency);
    }

    public function compareTo(self $other): int
    {
        $this->assertSameCurrency($other);
        return bccomp($this->amount, $other->amount, $this->currency->minorUnits());
    }

    private function assertSameCurrency(self $other): void
    {
        if ($other->currency !== $this->currency) {
            throw new CurrencyMismatch('Money arithmetic requires the same currency.');
        }
    }

    public function equals(self $other): bool
    {
        return $this->currency === $other->currency && $this->amount === $other->amount;
    }

    public function isPositive(): bool
    {
        return bccomp($this->amount, '0', $this->currency->minorUnits()) > 0;
    }

    public function isZero(): bool
    {
        return bccomp($this->amount, '0', $this->currency->minorUnits()) === 0;
    }

    public function negate(): self
    {
        return self::normalized(bcsub('0', $this->amount, $this->currency->minorUnits()), $this->currency);
    }

    public function multiplyByRate(Rate $rate, Rounding $mode = Rounding::HALF_UP): self
    {
        $scale = $this->currency->minorUnits();
        $product = bcmul($this->amount, $rate->value, $scale + 6);
        return match ($mode) {
            Rounding::HALF_UP => self::normalized(self::roundHalfUp($product, $scale), $this->currency),
        };
    }

    public function percentOf(self $base): Percent
    {
        $this->assertSameCurrency($base);
        $numerator = bcmul($this->amount, '100', $this->currency->minorUnits());
        // One guard digit distinguishes every HALF_UP tie without preliminary rounding.
        return Percent::of(self::roundHalfUp(bcdiv($numerator, $base->amount, 5), 4));
    }

    /**
     * @param numeric-string $value
     * @return numeric-string
     */
    private static function roundHalfUp(string $value, int $scale): string
    {
        $halfUnit = bcdiv('5', bcpow('10', (string) ($scale + 1), 0), $scale + 1);
        return str_starts_with($value, '-') ? bcsub($value, $halfUnit, $scale) : bcadd($value, $halfUnit, $scale);
    }

    /** @return list<self> Largest remainders first, original argument order breaks ties. */
    public function allocate(int ...$ratios): array
    {
        $total = '0';
        foreach ($ratios as $ratio) {
            if ($ratio < 0) {
                throw new InvalidArgumentException('Allocation ratios must be nonnegative.');
            }
            $total = bcadd($total, (string) $ratio, 0);
        }
        if ($total === '0') {
            throw new InvalidArgumentException('Allocation requires a positive total ratio.');
        }

        $minor = $this->toMinor();
        $magnitude = (string) abs($minor);
        $remaining = abs($minor);
        $shares = [];
        $remainders = [];
        foreach (array_values($ratios) as $index => $ratio) {
            $product = bcmul($magnitude, (string) $ratio, 0);
            $shares[$index] = (int) bcdiv($product, $total, 0);
            $remaining -= $shares[$index];
            $remainders[$index] = bcmod($product, $total, 0);
        }

        $order = array_keys($shares);
        usort($order, static fn (int $a, int $b): int => bccomp($remainders[$b], $remainders[$a], 0) ?: $a <=> $b);
        foreach (array_slice($order, 0, $remaining) as $index) {
            ++$shares[$index];
        }

        return array_map(fn (int $share): self => self::ofMinor($minor < 0 ? -$share : $share, $this->currency), array_values($shares));
    }

    public function toString(): string
    {
        return $this->amount;
    }

    public function toMinor(): int
    {
        return (int) str_replace('.', '', $this->amount);
    }

    public function currency(): Currency
    {
        return $this->currency;
    }

    /** @return array{amount: string, currency: string} */
    public function jsonSerialize(): array
    {
        return ['amount' => $this->amount, 'currency' => $this->currency->value];
    }
}
