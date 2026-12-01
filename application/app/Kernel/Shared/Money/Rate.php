<?php

declare(strict_types=1);

namespace App\Kernel\Shared\Money;

use InvalidArgumentException;

final readonly class Rate
{
    /** @param numeric-string $value */
    private function __construct(public string $value) {}

    public static function of(mixed $decimal): self
    {
        if (!is_string($decimal) || !is_numeric($decimal) || preg_match('/\A-?[0-9]+(?:\.[0-9]{1,6})?\z/', $decimal) !== 1) {
            throw new InvalidArgumentException('A rate requires a decimal string with up to six fractional digits.');
        }

        return new self($decimal);
    }
}
