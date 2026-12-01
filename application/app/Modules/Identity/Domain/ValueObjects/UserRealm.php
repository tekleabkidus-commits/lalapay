<?php

declare(strict_types=1);

namespace App\Modules\Identity\Domain\ValueObjects;

enum UserRealm: string
{
    case Agent = 'AGENT';
    case Tenant = 'TENANT';
    case Saas = 'SAAS';
}
