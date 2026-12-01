<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;
use SensitiveParameter;

/** All identity fields must come from the current server-side provider scope and its canonicalized request. */
final readonly class ProviderRequestIdentity
{
    public function __construct(
        public TenantId $tenant, public int $integrationId, public int $credentialId, public string $operation,
        #[SensitiveParameter] private string $key, public string $requestHash, public string $intentReference,
    ) {
        if ($integrationId < 1 || $credentialId < 1 || trim($operation) === '' || $key === '' || strlen($key) > 128
            || trim($requestHash) === '' || trim($intentReference) === '') {
            throw new InvalidArgumentException('Incomplete provider request identity.');
        }
    }

    /** @return list<int|string> Bind only to the prepared primary query, outside application query logs. */
    public function claimLookup(): array
    {
        return [$this->tenant->value, (string) $this->credentialId, $this->operation, $this->key];
    }

    public function matchesKey(mixed $stored): bool
    {
        return is_string($stored) && hash_equals($this->key, $stored);
    }
}
