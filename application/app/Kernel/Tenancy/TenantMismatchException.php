<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use App\Kernel\Errors\ApplicationException;
use App\Kernel\Errors\ErrorCode;

final class TenantMismatchException extends ApplicationException
{
    public function __construct() { parent::__construct(ErrorCode::TenantMismatch); }
}
