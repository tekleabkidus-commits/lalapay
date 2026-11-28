<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** E0.05 must bind this to the durable, safely redacted audit stream. */
interface SecretAccessAuditor
{
    /** @param array<string, string> $metadata Closed, scalar, non-secret metadata only. */
    public function record(array $metadata): void;
}

