<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

enum CallbackTransportRejection
{
    case InvalidSignature;
    case InvalidTimestamp;
    case UnparseableBody;
}
