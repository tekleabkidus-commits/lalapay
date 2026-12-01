<?php

declare(strict_types=1);

namespace App\Kernel\Events;

enum OutboxDeliveryDisposition
{
    case PreviouslyApplied;
    case OlderResourceVersion;
    case RequiresConsumerGuards;
}
