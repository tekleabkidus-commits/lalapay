<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

enum HttpStatusClass: string
{
    case Informational = '1xx';
    case Success = '2xx';
    case Redirection = '3xx';
    case ClientError = '4xx';
    case ServerError = '5xx';
    case Other = 'other';

    public static function fromStatus(int $status): self
    {
        return match (intdiv($status, 100)) {
            1 => self::Informational,
            2 => self::Success,
            3 => self::Redirection,
            4 => self::ClientError,
            5 => self::ServerError,
            default => self::Other,
        };
    }
}
