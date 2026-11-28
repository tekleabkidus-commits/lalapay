<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use App\Kernel\Secrets\InvalidSecretReferenceException;
use App\Kernel\Secrets\SecretAccessDeniedException;
use App\Kernel\Secrets\SecretUnavailableException;
use Throwable;

/** Internal diagnostic categories, not public API error codes. */
enum DiagnosticCause: string
{
    case Unclassified = 'UNCLASSIFIED';
    case SecretReferenceInvalid = 'SECRET_REFERENCE_INVALID';
    case SecretAccessDenied = 'SECRET_ACCESS_DENIED';
    case SecretUnavailable = 'SECRET_UNAVAILABLE';

    public static function fromThrowable(Throwable $error): self
    {
        return match (true) {
            $error instanceof InvalidSecretReferenceException => self::SecretReferenceInvalid,
            $error instanceof SecretAccessDeniedException => self::SecretAccessDenied,
            $error instanceof SecretUnavailableException => self::SecretUnavailable,
            default => self::Unclassified,
        };
    }
}
