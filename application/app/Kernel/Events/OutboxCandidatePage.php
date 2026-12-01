<?php

declare(strict_types=1);

namespace App\Kernel\Events;

final readonly class OutboxCandidatePage
{
    /** @param list<OutboxObservation> $due */
    public function __construct(public array $due, public ?int $continueAfterId) {}
}
