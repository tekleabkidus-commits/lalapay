<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

final class MissingTenantContextException extends ApplicationException
{
    public function __construct()
    {
        parent::__construct(ErrorCode::MissingTenantContext);
    }
}
