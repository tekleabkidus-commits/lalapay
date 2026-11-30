<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\ValueObjects;

enum TenantStatus: string
{
    case Active = 'ACTIVE';
    case Suspended = 'SUSPENDED';
    case Offboarding = 'OFFBOARDING';
    case Terminated = 'TERMINATED';

    /** Lifecycle precondition only. Feature, actor and operation policies still apply. */
    public function acceptsNewPaymentOrTransfer(): bool
    {
        return $this === self::Active;
    }

    public function permitsRecoveryAndWindDown(): bool
    {
        return $this !== self::Terminated;
    }

    /** Shape of the lifecycle graph; this does not evaluate checklists or execute a transition. */
    public function canTransitionTo(self $next): bool
    {
        return match ($this) {
            self::Active => in_array($next, [self::Suspended, self::Offboarding], true),
            self::Suspended => in_array($next, [self::Active, self::Offboarding], true),
            self::Offboarding => $next === self::Terminated,
            self::Terminated => false,
        };
    }
}
