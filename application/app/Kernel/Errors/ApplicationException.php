<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use RuntimeException;
use Throwable;

abstract class ApplicationException extends RuntimeException
{
    protected function __construct(public readonly ErrorCode $errorCode, ?Throwable $previous = null)
    {
        parent::__construct($errorCode->message(), 0, $previous);
    }
}
