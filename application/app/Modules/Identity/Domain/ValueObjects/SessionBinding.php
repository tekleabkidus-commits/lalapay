<?php

declare(strict_types=1);

namespace App\Modules\Identity\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Server-side observation coordinates. sessionRef is the stored reference, never a cookie. */
final readonly class SessionBinding
{
    public function __construct(
        public UserRealm $realm,
        public ?TenantId $tenant,
        public int $userId,
        private string $sessionRef,
    ) {
        if ($userId < 1 || trim($sessionRef) === '' || ($realm === UserRealm::Saas) !== ($tenant === null)) {
            throw new InvalidArgumentException('Invalid session binding.');
        }
    }

    /** The opaque, already-stored session reference used by the Identity projection reader. */
    public function storedReference(): string
    {
        return $this->sessionRef;
    }

    public function matches(self $other): bool
    {
        return $this->realm === $other->realm
            && $this->tenant?->value === $other->tenant?->value
            && $this->userId === $other->userId
            && hash_equals($this->sessionRef, $other->sessionRef);
    }
}
