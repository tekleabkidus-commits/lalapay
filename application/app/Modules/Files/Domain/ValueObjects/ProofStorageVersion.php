<?php

declare(strict_types=1);

namespace App\Modules\Files\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use DateTimeZone;
use InvalidArgumentException;

/** The completed upload's owner-recorded locator. Never accepts a client filename or arbitrary object path. */
final readonly class ProofStorageVersion
{
    public string $key;

    public function __construct(
        public TenantId $tenant, public string $environment, public string $entityType, public int $entityId,
        DateTimeImmutable $keyDate, string $objectUuid, public string $storageVersion, ?string $extension = null,
    ) {
        if (preg_match('/\A[a-z0-9][a-z0-9_-]*\z/', $environment) !== 1
            || !in_array($entityType, ['deposit', 'funding_request', 'debt_write_off_case', 'debt_write_off_recovery'], true)
            || $entityId < 1 || trim($storageVersion) === ''
            || ($extension !== null && preg_match('/\A[a-zA-Z0-9]+\z/', $extension) !== 1)
            || preg_match('/\A[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}\z/', $objectUuid) !== 1) {
            throw new InvalidArgumentException('Invalid immutable proof storage version.');
        }
        $period = $keyDate->setTimezone(new DateTimeZone('UTC'))->format('Y/m');
        $this->key = "{$environment}/proof/t{$tenant->value}/{$period}/{$entityType}/{$entityId}/{$objectUuid}".($extension === null ? '' : '.'.$extension);
    }

    public function receipt(string $sha256): SealedEvidenceVersion
    {
        return new SealedEvidenceVersion($this->tenant, $this->entityType, (string) $this->entityId,
            $this->key, $this->storageVersion, $sha256);
    }
}
