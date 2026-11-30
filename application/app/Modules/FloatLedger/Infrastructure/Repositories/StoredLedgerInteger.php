<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Infrastructure\Repositories;

use InvalidArgumentException;

/** PostgreSQL BIGINT identifiers and entry sequences can arrive as integers or decimal strings. */
final class StoredLedgerInteger
{
    public static function positive(mixed $value): int
    {
        if (is_int($value) && $value > 0) {
            return $value;
        }
        if (!is_string($value) || !ctype_digit($value) || (int) $value < 1 || (string) (int) $value !== $value) {
            throw new InvalidArgumentException('Expected a positive stored bigint.');
        }
        return (int) $value;
    }
}
