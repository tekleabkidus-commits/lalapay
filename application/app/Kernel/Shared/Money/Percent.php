<?php

declare(strict_types=1);

namespace App\Kernel\Shared\Money;

use InvalidArgumentException;

final readonly class Percent
{
    private function __construct(public string $value) {}

    public static function of(mixed $decimal): self
    {
        if (!is_string($decimal) || preg_match('/\A-?[0-9]+\.[0-9]{4}\z/', $decimal) !== 1) {
            throw new InvalidArgumentException('A percentage requires a decimal string with four fractional digits.');
        }

        return new self($decimal);
    }
}
