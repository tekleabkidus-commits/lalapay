<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Permanent uniqueness scope for the client UUID used by backend/04 Flows 17–21. */
final readonly class StaffOperationReference
{
    public string $uuid;

    public function __construct(public TenantId $tenant, string $uuid)
    {
        if (preg_match('/\A[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\z/i', $uuid) !== 1) {
            throw new InvalidArgumentException('The staff operation reference must be a UUID.');
        }
        $this->uuid = strtolower($uuid);
    }

    public function equals(self $other): bool
    {
        return $this->tenant->value === $other->tenant->value && $this->uuid === $other->uuid;
    }
}
