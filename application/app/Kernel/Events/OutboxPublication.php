<?php

declare(strict_types=1);

namespace App\Kernel\Events;

enum OutboxPublication: string
{
    case Pending = 'PENDING';
    case Published = 'PUBLISHED';
    case Failed = 'FAILED';
    case Dead = 'DEAD';
}
