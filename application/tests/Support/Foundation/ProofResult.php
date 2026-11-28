<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

final readonly class ProofResult
{
    public function __construct(public ProbeRecord $record, public string $eventId) {}
}
