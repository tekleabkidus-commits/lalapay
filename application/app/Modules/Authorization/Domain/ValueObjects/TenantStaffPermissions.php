<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;

/** One person's IAM observation for a single tenant-context binding. Only active assigned roles feed roleGrants. */
final readonly class TenantStaffPermissions
{
    /**
     * @param list<list<string>> $roleGrants
     * @param list<string> $allows
     * @param list<string> $denies
     * @param list<string> $boundary
     */
    public function __construct(
        private string $realm,
        private TenantId $tenant,
        private int $userId,
        private bool $active,
        public bool $mfaEnrolled,
        private array $roleGrants,
        private array $allows,
        private array $denies,
        private array $boundary,
    ) {}

    public function holds(TenantId $tenant, int $userId, TenantStaffPermission $permission): bool
    {
        $key = $permission->value;
        if ($this->realm !== 'TENANT' || !$this->active || $userId < 1 || $userId !== $this->userId
            || $tenant !== $this->tenant || !in_array($key, $this->boundary, true)
            || in_array($key, $this->denies, true)) {
            return false;
        }

        if (in_array($key, $this->allows, true)) {
            return true;
        }
        foreach ($this->roleGrants as $grants) {
            if (in_array($key, $grants, true)) {
                return true;
            }
        }
        return false;
    }
}
