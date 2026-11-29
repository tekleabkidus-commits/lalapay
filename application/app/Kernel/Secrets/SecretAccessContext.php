<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

use App\Kernel\Correlation\CorrelationId;

/** Consumer is a configured service identifier; never pass arbitrary request text here. */
final readonly class SecretAccessContext
{
    public string $correlationId;

    public function __construct(public string $consumer, CorrelationId|string $correlationId)
    {
        // Request tracking IDs and service-supplied strings have distinct source contracts.
        $valid = $correlationId instanceof CorrelationId
            ? CorrelationId::accepts($correlationId->value)
            : preg_match('/\\A[A-Za-z0-9][A-Za-z0-9_.:-]{7,127}\\z/D', $correlationId) === 1;
        if (preg_match('/\\A[A-Za-z][A-Za-z0-9_.:-]{0,127}\\z/D', $consumer) !== 1
            || !$valid) {
            throw new \InvalidArgumentException('Secret access context is invalid.');
        }
        $this->correlationId = $correlationId instanceof CorrelationId ? $correlationId->value : $correlationId;
    }
}

