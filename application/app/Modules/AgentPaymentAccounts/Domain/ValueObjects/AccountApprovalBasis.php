<?php

declare(strict_types=1);

namespace App\Modules\AgentPaymentAccounts\Domain\ValueObjects;

use DateTimeImmutable;

/** Historical evidence supplied by the policy, identity and authorization owners for this exact decision. */
final readonly class AccountApprovalBasis
{
    private function __construct(
        private PaymentAccountVersion $version, private DateTimeImmutable $decidedAt,
        private string $mode, private ?int $decider, private bool $qualified,
    ) {}

    public static function manual(
        PaymentAccountVersion $version, DateTimeImmutable $at, string $versionCreatorRealm, int $versionCreatorId,
        int $checkerId, bool $heldApprovalPermission, bool $hadFreshActionMfa,
    ): self {
        $distinctCreator = match ($versionCreatorRealm) {
            'TENANT_USER' => $versionCreatorId > 0 && $versionCreatorId !== $checkerId,
            'AGENT' => $versionCreatorId === $version->agentId,
            default => false,
        };
        return new self($version, $at, 'ADMIN_APPROVAL_REQUIRED', $checkerId,
            $distinctCreator && $checkerId > 0 && $heldApprovalPermission && $hadFreshActionMfa);
    }

    public static function automatic(PaymentAccountVersion $version, DateTimeImmutable $at, ?int $decider, bool $trustedPolicyApplied): self
    {
        return new self($version, $at, 'AUTO_APPROVE', $decider,
            ($decider === null || $decider > 0) && $trustedPolicyApplied);
    }

    public function matches(PaymentAccountVersion $version, DateTimeImmutable $at, string $mode, ?int $decider): bool
    {
        return $this->qualified && $this->version->tenant === $version->tenant && $this->version->agentId === $version->agentId
            && $this->version->methodId === $version->methodId && $this->version->accountId === $version->accountId
            && $this->version->versionId === $version->versionId && $this->version->versionNumber === $version->versionNumber
            && $this->decidedAt == $at && $this->mode === $mode && $this->decider === $decider;
    }
}
