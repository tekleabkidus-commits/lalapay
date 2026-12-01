<?php

declare(strict_types=1);

namespace App\Modules\AgentHierarchy\Infrastructure\Repositories;

use UnexpectedValueException;

final class HierarchyId
{
    public static function fromStorage(mixed $value): int
    {
        if ((!is_int($value) && !is_string($value)) || (int) $value < 1 || (string) (int) $value !== (string) $value) {
            throw new UnexpectedValueException('Invalid stored hierarchy ID.');
        }
        return (int) $value;
    }
}
