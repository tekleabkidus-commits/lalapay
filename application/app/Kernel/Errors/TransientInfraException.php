<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use Throwable;

/** Escaped infrastructure failure; this exception does not schedule or perform retries. */
final class TransientInfraException extends ApplicationException
{
    public function __construct(?Throwable $previous = null)
    {
        parent::__construct(ErrorCode::ServiceUnavailable, $previous);
    }
}
