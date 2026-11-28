<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use InvalidArgumentException;

/** The caller must supply a real authorized resource version, if refresh can resolve it. */
final class StateConflictException extends ApplicationException
{
    public function __construct(public readonly ?int $resourceVersion = null)
    {
        if ($resourceVersion !== null && $resourceVersion < 0) {
            throw new InvalidArgumentException('Resource version must be nonnegative.');
        }
        parent::__construct(ErrorCode::StaleResourceVersion);
    }
}
