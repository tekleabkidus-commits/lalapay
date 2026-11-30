<?php

declare(strict_types=1);

namespace App\Kernel\Shared\Money;

/** Catalog minor units from backend/11 §3.1. Only ETB is enabled in V1. */
enum Currency: string
{
    case ETB = 'ETB';
    case USD = 'USD';
    case EUR = 'EUR';
    case KES = 'KES';
    case NGN = 'NGN';
    case TZS = 'TZS';
    case GHS = 'GHS';
    case UGX = 'UGX';
    case RWF = 'RWF';
    case JPY = 'JPY';
    case KWD = 'KWD';
    case BHD = 'BHD';

    public function minorUnits(): int
    {
        return match ($this) {
            self::UGX, self::RWF, self::JPY => 0,
            self::KWD, self::BHD => 3,
            default => 2,
        };
    }

    public function isEnabled(): bool
    {
        return $this === self::ETB;
    }
}
