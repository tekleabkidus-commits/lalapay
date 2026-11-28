<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/**
 * Internal adapter seam. Only SecretResolver may call read in application code.
 * Adapter implementations must sanitize vendor failures and must not log or cache material.
 */
interface SecretStore
{
    public function read(SecretReference $reference): SecretValue;
}

