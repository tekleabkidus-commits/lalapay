<?php

declare(strict_types=1);

namespace App\Kernel\Clock;

interface Clock
{
    public function now(): \DateTimeImmutable;
}
