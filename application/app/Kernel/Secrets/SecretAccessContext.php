<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** Consumer is a configured service identifier; never pass arbitrary request text here. */
final readonly class SecretAccessContext
{
    public function __construct(public string $consumer, public string $correlationId)
    {
        if (preg_match('/\\A[A-Za-z][A-Za-z0-9_.:-]{0,127}\\z/D', $consumer) !== 1
            || preg_match('/\\A[A-Za-z0-9][A-Za-z0-9_.:-]{7,127}\\z/D', $correlationId) !== 1) {
            throw new \InvalidArgumentException('Secret access context is invalid.');
        }
    }
}

