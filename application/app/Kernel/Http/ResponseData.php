<?php

declare(strict_types=1);

namespace App\Kernel\Http;

/** Implement only for an owner-reviewed public projection; never raw input or models. */
interface ResponseData
{
    /** @return array<string, mixed> */
    public function toResponseData(): array;
}
