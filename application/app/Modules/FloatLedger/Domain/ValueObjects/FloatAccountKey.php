<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

final readonly class FloatAccountKey
{
    public function __construct(public TenantId $tenantId, public int $accountId)
    {
        if ($accountId < 1) {
            throw new InvalidArgumentException('Float account identifier must be positive.');
        }
    }

    public function equals(self $other): bool
    {
        return $this->tenantId->value === $other->tenantId->value && $this->accountId === $other->accountId;
    }

    /**
     * Step 2 of backend/04 §5. The writer takes admission, operation gates and transaction rows first.
     *
     * @return non-empty-list<self> Distinct same-tenant account keys, ascending by bigint primary key.
     */
    public static function inLockOrder(self $first, self ...$others): array
    {
        $byId = [$first->accountId => $first];
        foreach ($others as $account) {
            if ($account->tenantId->value !== $first->tenantId->value) {
                throw new InvalidArgumentException('Account lock set spans tenants.');
            }
            $byId[$account->accountId] = $account;
        }

        $keys = array_values($byId);
        usort($keys, static fn (self $a, self $b): int => $a->accountId <=> $b->accountId);
        return $keys;
    }
}
