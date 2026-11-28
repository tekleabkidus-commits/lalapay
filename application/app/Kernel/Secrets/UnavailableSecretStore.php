<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** Default denial until an approved environment adapter is explicitly bound. */
final class UnavailableSecretStore implements SecretStore
{
    public function read(SecretReference $reference): SecretValue
    {
        throw new SecretUnavailableException('Secret store is not configured.');
    }
}
