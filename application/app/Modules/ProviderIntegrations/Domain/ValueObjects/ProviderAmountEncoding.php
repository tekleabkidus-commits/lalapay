<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use DomainException;

/** Numeric representations declared by a pinned adapter under domains/19 §5 and backend/11 §7. */
enum ProviderAmountEncoding: string
{
    case DecimalString = 'decimal_string';
    case MinorUnitInteger = 'minor_unit_integer';
    case FloatJson = 'float_json';

    public function encode(Money $amount): string|int
    {
        $this->requireExactTransport($amount->currency());
        return $this === self::DecimalString ? $amount->toString() : $amount->toMinor();
    }

    public function decode(mixed $encoded, Currency $currency): Money
    {
        $this->requireExactTransport($currency);
        return $this === self::DecimalString
            ? Money::fromWire(['amount' => $encoded, 'currency' => $currency->value])
            : Money::ofMinor($encoded, $currency);
    }

    private function requireExactTransport(Currency $currency): void
    {
        if (!$currency->isEnabled()) {
            throw new DomainException('Provider amount currency is disabled.');
        }
        if ($this === self::FloatJson) {
            throw new DomainException('Float JSON requires provider-specific proof of exact scale.');
        }
    }
}
