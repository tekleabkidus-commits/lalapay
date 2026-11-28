<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Correlation\CorrelationId;

/** Test-only command: stable caller-retained UUIDs, never caller-supplied tenant/resource IDs. */
final readonly class RecordFoundationProof
{
    public function __construct(public string $probeRef, public string $eventId, public CorrelationId $correlationId)
    {
        foreach ([$probeRef, $eventId] as $id) {
            if (preg_match('/\A[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\z/D', $id) !== 1) {
                throw new \InvalidArgumentException('A canonical version-4 UUID is required.');
            }
        }
    }
}
