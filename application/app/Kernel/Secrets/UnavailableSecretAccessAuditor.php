<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** E0.05 must provide verified durable metadata delivery; no silent no-op sink. */
final class UnavailableSecretAccessAuditor implements SecretAccessAuditor
{
    public function record(array $metadata): void
    {
        throw new SecretUnavailableException('Secret access audit is not configured.');
    }
}
