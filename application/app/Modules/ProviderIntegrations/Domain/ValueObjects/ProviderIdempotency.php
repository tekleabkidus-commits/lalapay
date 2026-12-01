<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum ProviderIdempotency: string
{
    case Native = 'NATIVE';
    case Emulated = 'EMULATED';
    case None = 'NONE';
}
