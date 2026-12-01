<?php

declare(strict_types=1);

namespace App\Modules\AgentPaymentAccounts\Domain\Rules;

use InvalidArgumentException;

/** Headroom for a new account or an additional activation, given owner-resolved counts.
 * This profile retains the baseline database index of at most one active account per method.
 */
final readonly class AccountCeilingGuard
{
    public function __construct(private int $storedPerMethod = 6, private int $activeTotal = 3)
    {
        if ($storedPerMethod < 0 || $activeTotal < 0) {
            throw new InvalidArgumentException('Account ceilings must be nonnegative.');
        }
    }

    public function canStoreAdditional(int $storedForMethod): bool
    {
        if ($storedForMethod < 0) {
            throw new InvalidArgumentException('Invalid stored account count.');
        }
        return $storedForMethod < $this->storedPerMethod;
    }

    public function canActivateAdditional(int $activeAcrossMethods, int $activeForMethod): bool
    {
        if ($activeForMethod < 0 || $activeAcrossMethods < $activeForMethod) {
            throw new InvalidArgumentException('Active account counts are inconsistent.');
        }
        return $activeAcrossMethods < $this->activeTotal && $activeForMethod === 0;
    }
}
