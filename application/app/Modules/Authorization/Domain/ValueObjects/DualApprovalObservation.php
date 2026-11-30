<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Domain\ValueObjects;

use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;

/** Read-side evidence comparison for the recorded checker. Never consumes an approval. */
final readonly class DualApprovalObservation
{
    public function __construct(
        private ApprovalBinding $binding,
        private string $status,
        private int $makerId,
        private ?int $checkerId,
        private DateTimeImmutable $createdAt,
        private ?DateTimeImmutable $decidedAt,
        private DateTimeImmutable $expiresAt,
    ) {}

    /**
     * The caller's realm and ID come from the session reader. The permission reader must
     * load each person's current tenant-scoped facts at decision time.
     * @param callable(TenantId, int): ?TenantStaffPermissions $readCurrentStaff
     */
    public function matchesForChecker(
        ApprovalBinding $expected,
        string $callerRealm,
        int $callerId,
        callable $readCurrentStaff,
        Clock $clock,
    ): bool {
        if ($this->status !== 'APPROVED' || !$this->binding->matches($expected)
            || $callerRealm !== 'TENANT' || $callerId < 1 || $callerId !== $this->checkerId
            || $this->makerId < 1 || $this->makerId === $callerId
            || $this->decidedAt === null || $this->createdAt > $this->decidedAt) {
            return false;
        }

        $tenant = $expected->tenant;
        $action = $expected->action;
        $maker = $readCurrentStaff($tenant, $this->makerId);
        $checker = $readCurrentStaff($tenant, $callerId);
        $now = $clock->now();

        return $this->decidedAt <= $now && $now < $this->expiresAt
            && $maker !== null && $maker->mfaEnrolled && $maker->holds($tenant, $this->makerId, $action->permission())
            && $checker !== null && $checker->mfaEnrolled && $checker->holds($tenant, $callerId, $action->permission())
            && ($action !== ApprovalAction::TransferRiskPolicy || $checker->holds($tenant, $callerId, TenantStaffPermission::AgentRiskFreeze));
    }
}
