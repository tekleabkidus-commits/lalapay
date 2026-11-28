<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use InvalidArgumentException;

/** A validated identifier, not evidence of authentication or ownership. */
final readonly class TenantId
{
    private function __construct(public int $value) {}

    public static function fromInt(int $value): self
    {
        if ($value < 1) { throw new InvalidArgumentException('Tenant identifier must be positive.'); }
        return new self($value);
    }
}
