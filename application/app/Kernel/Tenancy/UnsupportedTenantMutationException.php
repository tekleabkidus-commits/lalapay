<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

/** An owned repository must implement and review this mutation before it can be enabled. */
final class UnsupportedTenantMutationException extends \LogicException
{
    public function __construct()
    {
        parent::__construct('This tenant mutation is not supported by the Foundation boundary.');
    }
}
