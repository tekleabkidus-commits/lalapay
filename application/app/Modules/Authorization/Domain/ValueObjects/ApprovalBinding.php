<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Payload digest is computed over the complete canonical intent by its domain owner. */
final readonly class ApprovalBinding
{
    public function __construct(
        public TenantId $tenant,
        private int $approvalId,
        public ApprovalAction $action,
        private string $resourceType,
        private int $resourceId,
        private string $payloadHash,
    ) {
        if ($approvalId < 1 || $resourceId < 1 || trim($resourceType) === ''
            || preg_match('/\A[a-f0-9]{64}\z/', $payloadHash) !== 1) {
            throw new InvalidArgumentException('Invalid approval binding.');
        }
    }

    public function matches(self $other): bool
    {
        return $this->tenant->value === $other->tenant->value
            && $this->approvalId === $other->approvalId
            && $this->action === $other->action
            && $this->resourceType === $other->resourceType
            && $this->resourceId === $other->resourceId
            && hash_equals($this->payloadHash, $other->payloadHash);
    }
}
