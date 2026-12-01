<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderAmountEncoding as Encoding;
use DomainException;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Random\Engine\Mt19937;
use Random\Randomizer;
use Tests\Fixtures\Provider\FakeFinancialProvider;

final class ProviderAmountEncodingTest extends TestCase
{
    public function test_fake_transports_round_trip_ten_thousand_seeded_etb_amounts_and_storage_boundaries(): void
    {
        $fake = new FakeFinancialProvider();
        $random = new Randomizer(new Mt19937(50703));
        $maximum = 999999999999999999;
        $minorUnits = [0, 1, 99, 9007199254740993, $maximum - 1, $maximum];
        for ($i = 0; $i < 10000; ++$i) {
            $minorUnits[] = $random->getInt(1, $maximum);
        }
        foreach ($minorUnits as $minor) {
            $amount = Money::ofMinor($minor, Currency::ETB);
            foreach ([Encoding::DecimalString, Encoding::MinorUnitInteger] as $encoding) {
                $received = $fake->roundTripAmount($amount, $encoding);
                self::assertSame($amount->jsonSerialize(), $received->jsonSerialize(), $encoding->value.' at '.$minor);
            }
        }
    }

    public function test_declared_representations_choose_different_json_types(): void
    {
        $amount = Money::of('90071992547409.93', Currency::ETB);
        self::assertSame('"90071992547409.93"', json_encode(Encoding::DecimalString->encode($amount), JSON_THROW_ON_ERROR));
        self::assertSame('9007199254740993', json_encode(Encoding::MinorUnitInteger->encode($amount), JSON_THROW_ON_ERROR));
    }

    public static function invalidValues(): array
    {
        return [
            [Encoding::DecimalString, 1], [Encoding::DecimalString, '0.1'],
            [Encoding::MinorUnitInteger, '1'], [Encoding::MinorUnitInteger, 1.1],
        ];
    }

    #[DataProvider('invalidValues')]
    public function test_decode_requires_the_declared_type_and_scale(Encoding $encoding, mixed $encoded): void
    {
        $this->expectException(InvalidArgumentException::class);
        $encoding->decode($encoded, Currency::ETB);
    }

    public static function unsupportedSettings(): array
    {
        return [
            [Encoding::FloatJson, Currency::ETB],
            [Encoding::DecimalString, Currency::USD], [Encoding::MinorUnitInteger, Currency::USD],
        ];
    }

    #[DataProvider('unsupportedSettings')]
    public function test_unqualified_transport_or_disabled_currency_cannot_encode(Encoding $encoding, Currency $currency): void
    {
        $this->expectException(DomainException::class);
        $encoding->encode(Money::ofMinor(1, $currency));
    }

    #[DataProvider('unsupportedSettings')]
    public function test_unqualified_transport_or_disabled_currency_cannot_decode(Encoding $encoding, Currency $currency): void
    {
        $this->expectException(DomainException::class);
        $encoding->decode(1, $currency);
    }
}
