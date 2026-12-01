<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

/** An exact positive BIGINT returned by the fixture's PostgreSQL driver. */
final class ReturnedIdentity
{
    public static function parse(mixed $value): ?int
    {
        if (is_int($value)) { return $value > 0 ? $value : null; }
        if (!is_string($value) || !ctype_digit($value)) { return null; }

        $id = (int) $value;
        return $id > 0 && (string) $id === $value ? $id : null;
    }
}
