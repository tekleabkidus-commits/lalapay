<?php

declare(strict_types=1);

namespace App\Modules\Files\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** The referencing entity and final upload version remain part of the identity even for identical bytes. */
final readonly class SealedEvidenceVersion
{
    public function __construct(
        private TenantId $tenant,
        private string $entityType,
        private string $entityRef,
        private string $fileRef,
        private string $version,
        private string $sha256,
    ) {
        if (trim($entityType) === '' || trim($entityRef) === '' || trim($fileRef) === '' || trim($version) === ''
            || preg_match('/\A[a-f0-9]{64}\z/', $sha256) !== 1) {
            throw new InvalidArgumentException('Invalid sealed evidence reference.');
        }
    }

    public function digest(): string
    {
        return $this->sha256;
    }

    public function matches(self $other): bool
    {
        return $this->tenant->value === $other->tenant->value
            && $this->entityType === $other->entityType
            && $this->entityRef === $other->entityRef
            && $this->fileRef === $other->fileRef
            && $this->version === $other->version
            && hash_equals($this->sha256, $other->sha256);
    }
}
