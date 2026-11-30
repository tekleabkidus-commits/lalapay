<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\CurrencyMismatch;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Shared\Money\Percent;
use App\Kernel\Shared\Money\Rate;
use DomainException;
use InvalidArgumentException;
use OverflowException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Random\Engine\Mt19937;
use Random\Randomizer;

final class MoneyTest extends TestCase
{
    public function test_exact_minor_unit_and_wire_round_trips(): void
    {
        $random = new Randomizer(new Mt19937(461));
        foreach ([0, -1, 99, -99, 9007199254740993, 999999999999999999, -999999999999999999] as $minor) {
            $money = Money::ofMinor($minor, Currency::ETB);
            self::assertSame($minor, $money->toMinor());
            self::assertTrue($money->equals(Money::fromWire(json_decode(json_encode($money, JSON_THROW_ON_ERROR), true))));
        }
        for ($i = 0; $i < 200; ++$i) {
            [$a, $b, $c] = array_map(fn () => $random->getInt(-10000000, 10000000), range(1, 3));
            [$x, $y, $z] = array_map(fn (int $n) => Money::ofMinor($n, Currency::ETB), [$a, $b, $c]);
            self::assertSame($a + $b - $c, $x->add($y)->subtract($z)->toMinor());
            self::assertTrue($x->add($y)->add($z)->equals($x->add($y->add($z))));
            self::assertSame($a <=> $b, $x->compareTo($y));
        }
        self::assertSame('1500.00', Money::of('1500.0', Currency::ETB)->toString());
        self::assertSame('0.00', Money::of('-0.00', Currency::ETB)->toString());
        self::assertSame('123', Money::ofMinor(123, Currency::UGX)->toString());
        self::assertSame(['amount' => '1500.00', 'currency' => 'ETB'], Money::fromWire(['amount' => '1500.00', 'currency' => 'ETB'])->jsonSerialize());
    }

    public static function invalidWire(): array
    {
        return [
            [null], ['4.00'], [[]], [['amount' => '0.00']], [['amount' => '0.00', 'currency' => []]],
            [['amount' => '0.00', 'currency' => 'USD']], [['amount' => '0.00', 'currency' => 'etb']],
            ...array_map(fn ($v) => [['amount' => $v, 'currency' => 'ETB']], [
                1500, 1500.00, '1500', '1500.0', '1500.000', "1500.00\n", ' 1.00', '1e2', '+1.00', '10000000000000000.00',
            ]),
        ];
    }

    #[DataProvider('invalidWire')]
    public function test_invalid_wire(mixed $wire): void
    {
        $this->expectException(InvalidArgumentException::class);
        Money::fromWire($wire);
    }

    public function test_one_final_rounding_away_from_zero_and_percent(): void
    {
        foreach ([['0.01', '0.5', '0.01'], ['0.03', '0.5', '0.02'], ['-0.03', '0.5', '-0.02'],
            ['0.01', '-0.499999', '0.00'], ['-0.01', '0.500001', '-0.01'],
            ['9999999999999999.99', '1.000000', '9999999999999999.99']] as [$input, $rate, $wanted]) {
            self::assertSame($wanted, Money::of($input, Currency::ETB)->multiplyByRate(Rate::of($rate))->toString());
        }
        foreach ([['1', '6', '16.6667'], ['-1', '32', '-3.1250'], ['1', '128', '0.7813'],
            ['-1', '128', '-0.7813'], ['1', '129', '0.7752']] as [$input, $base, $wanted]) {
            self::assertSame($wanted, Money::of($input, Currency::ETB)->percentOf(Money::of($base, Currency::ETB))->value);
        }
    }

    public function test_allocation_uses_largest_remainders_and_breaks_ties_in_ratio_order(): void
    {
        foreach ([[2, [1, 2, 3], [0, 1, 1]], [2, [1, 1, 1], [1, 1, 0]], [-2, [1, 1, 1], [-1, -1, 0]],
            [3, [PHP_INT_MAX, 0, PHP_INT_MAX], [2, 0, 1]], [0, [0, 3], [0, 0]]] as [$total, $ratios, $expected]) {
            $shares = Money::ofMinor($total, Currency::ETB)->allocate(...$ratios);
            self::assertSame($expected, array_map(fn (Money $share) => $share->toMinor(), $shares));
        }
        $random = new Randomizer(new Mt19937(804));
        for ($i = 0; $i < 120; ++$i) {
            $ratio = [$random->getInt(0, 5000), $random->getInt(1, 5000), $random->getInt(0, 5000)];
            $amount = $random->getInt(-10000000000, 10000000000);
            $shares = Money::ofMinor($amount, Currency::ETB)->allocate(...$ratio);
            $units = array_map(fn (Money $share) => $share->toMinor(), $shares);
            self::assertSame($amount, array_sum($units));
            foreach ($units as $index => $unitsAllocated) {
                $lower = intdiv(abs($amount) * $ratio[$index], array_sum($ratio));
                self::assertContains(abs($unitsAllocated), [$lower, $lower + 1]);
            }
        }
    }

    public static function invalidOperations(): array
    {
        $cent = Money::ofMinor(1, Currency::ETB);
        $max = Money::ofMinor(999999999999999999, Currency::ETB);
        $usd = Money::ofMinor(1, Currency::USD);
        return [
            [fn () => Money::ofMinor(1.1, Currency::ETB), InvalidArgumentException::class],
            [fn () => Money::ofMinor(PHP_INT_MIN, Currency::ETB), OverflowException::class],
            [fn () => Money::of('1.000', Currency::ETB), InvalidArgumentException::class],
            [fn () => Money::of('0.001', Currency::KWD), DomainException::class],
            [fn () => $max->add($cent), OverflowException::class],
            [fn () => $max->negate()->subtract($cent), OverflowException::class],
            [fn () => $max->multiplyByRate(Rate::of('2')), OverflowException::class],
            [fn () => $cent->percentOf(Money::ofMinor(0, Currency::ETB)), \DivisionByZeroError::class],
            [fn () => $cent->compareTo($usd), CurrencyMismatch::class],
            [fn () => $cent->add($usd), CurrencyMismatch::class],
            [fn () => $cent->percentOf($usd), CurrencyMismatch::class],
            [fn () => $cent->allocate(0, 0), InvalidArgumentException::class],
            [fn () => $cent->allocate(-1, 2), InvalidArgumentException::class],
            [fn () => Rate::of('0.0123456'), InvalidArgumentException::class],
            [fn () => Percent::of('1.255'), InvalidArgumentException::class],
        ];
    }

    #[DataProvider('invalidOperations')]
    public function test_invalid_domain_values(callable $operation, string $error): void
    {
        $this->expectException($error);
        $operation();
    }
}
