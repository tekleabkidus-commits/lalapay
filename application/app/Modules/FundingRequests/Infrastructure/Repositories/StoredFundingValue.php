<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Infrastructure\Repositories;

use UnexpectedValueException;

final class StoredFundingValue
{
    public static function id(mixed $value): int
    {
        if ((!is_int($value) && !is_string($value)) || (int) $value < 1 || (string) (int) $value !== (string) $value) {
            throw new UnexpectedValueException('Invalid funding record identifier.');
        }
        return (int) $value;
    }

    public static function flag(mixed $value): ?bool
    {
        return match ($value) {
            null => null, true, 1, '1', 't' => true, false, 0, '0', 'f' => false,
            default => throw new UnexpectedValueException('Invalid stored funding flag.'),
        };
    }

    public static function reference(mixed $value): bool
    {
        return is_string($value) && preg_match('/\AFR-[0-7][0-9A-HJKMNP-TV-Z]{25}\z/', $value) === 1;
    }
}
