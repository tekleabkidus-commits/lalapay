<?php

declare(strict_types=1);

namespace App\Kernel\Events;

use InvalidArgumentException;

/** An already-applied event supplied by the specific consumer's receipt store or offline fixture. */
final readonly class OutboxConsumerReceipt
{
    public function __construct(public string $consumer, public OutboxObservation $event)
    {
        if (trim($consumer) === '') {
            throw new InvalidArgumentException('A consumer identity is required.');
        }
    }
}
