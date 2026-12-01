<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Infrastructure\Repositories;

use App\Kernel\Clock\Clock;
use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use InvalidArgumentException;

/** Aggregate the current finance queue from its stored deadlines under one tenant binding. */
final readonly class FundingReviewQueueReader
{
    public function __construct(private TenantReadSnapshot $snapshot, private Clock $clock) {}

    /**
     * Null means the observation is incomplete. An empty queue has zero depth and no oldest age.
     * @return array{depth:int, oldest_open_seconds:?int, past_review_deadline:int}|null
     */
    public function observe(int $maximumRows): ?array
    {
        if ($maximumRows < 1 || $maximumRows === PHP_INT_MAX) {
            throw new InvalidArgumentException('A positive row budget with room for lookahead is required.');
        }

        return $this->snapshot->run(function (Connection $connection, TenantId $tenant) use ($maximumRows): ?array {
            $rows = $connection->select(<<<'SQL'
                SELECT created_at, review_sla_at FROM public.float_funding_requests
                WHERE tenant_id = ? AND status IN ('SUBMITTED', 'UNDER_REVIEW', 'APPROVED')
                ORDER BY created_at, id LIMIT ?
                SQL, [$tenant->value, $maximumRows + 1], false);
            if (count($rows) > $maximumRows) {
                return null;
            }

            $observedAt = $this->clock->now();
            $oldest = null;
            $pastDeadline = 0;
            foreach ($rows as $row) {
                $created = StoredInstant::tryParse($row->created_at);
                $deadline = StoredInstant::tryParse($row->review_sla_at);
                if ($created === null || $deadline === null || $created > $observedAt || $deadline < $created) {
                    return null;
                }
                if ($oldest === null || $created < $oldest) {
                    $oldest = $created;
                }
                if ($deadline < $observedAt) {
                    ++$pastDeadline;
                }
            }
            $age = null;
            if ($oldest !== null) {
                $age = $observedAt->getTimestamp() - $oldest->getTimestamp();
                if ($observedAt->format('u') < $oldest->format('u')) {
                    --$age;
                }
            }
            return ['depth' => count($rows), 'oldest_open_seconds' => $age, 'past_review_deadline' => $pastDeadline];
        });
    }
}
