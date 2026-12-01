<?php

declare(strict_types=1);

namespace App\Kernel\Clock;

use DateTimeImmutable;
use UnexpectedValueException;

/** Parse the timezone-qualified timestamp returned by a primary database or an offline fixture. */
final class StoredInstant
{
    public static function parse(mixed $value): DateTimeImmutable
    {
        if (!is_string($value) || preg_match('/\A\d{4}-\d\d-\d\d[T ](?:[01]\d|2[0-3]):[0-5]\d:[0-5]\d(?:\.\d{1,6})?(?:Z|[+-](?:0\d|1[0-5])(?::?[0-5]\d)?)\z/', $value) !== 1) {
            throw new UnexpectedValueException('Expected a timezone-qualified stored instant.');
        }
        $instant = date_create_immutable($value);
        if ($instant === false || DateTimeImmutable::getLastErrors() !== false) {
            throw new UnexpectedValueException('Invalid stored instant.');
        }
        return $instant;
    }

    public static function tryParse(mixed $value): ?DateTimeImmutable
    {
        try {
            return self::parse($value);
        } catch (UnexpectedValueException) {
            return null;
        }
    }
}
