<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Row-order portion of backend/04 §5. Resolve admission and operation gates before these rows. */
final readonly class FinancialRowLockOrder
{
    /** @var list<int> */
    public array $transactionIds;

    /** @var list<FloatAccountKey> */
    public array $accounts;

    /** @var list<int> */
    public array $agentIds;

    /**
     * Transaction IDs must be from the owner flow's transaction relation and already tenant-bound.
     *
     * @param list<mixed> $transactionIds
     * @param list<FloatAccountKey> $accounts
     * @param list<mixed> $agentIds
     */
    public function __construct(public TenantId $tenant, array $transactionIds, array $accounts, array $agentIds)
    {
        foreach ($accounts as $account) {
            if ($account->tenantId->value !== $tenant->value) {
                throw new InvalidArgumentException('Account lock set spans tenants.');
            }
        }

        $this->transactionIds = self::orderedIds($transactionIds);
        $this->accounts = $accounts === [] ? [] : FloatAccountKey::inLockOrder(...$accounts);
        $this->agentIds = self::orderedIds($agentIds);
    }

    /**
     * @param list<mixed> $ids
     * @return list<int>
     */
    private static function orderedIds(array $ids): array
    {
        $unique = [];
        foreach ($ids as $id) {
            if (!is_int($id) || $id < 1) {
                throw new InvalidArgumentException('Financial row identifiers must be positive integers.');
            }
            $unique[$id] = $id;
        }
        ksort($unique, SORT_REGULAR);

        return array_values($unique);
    }
}
