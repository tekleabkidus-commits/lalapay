<?php

declare(strict_types=1);

namespace App\Modules\Audit\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Events\PaymentEventHistory;
use App\Kernel\Events\PaymentEventReader;
use Illuminate\Database\Connection;
use InvalidArgumentException;

final readonly class RecordedPaymentEventReader implements PaymentEventReader
{
    public function __construct(private TenantContext $context) {}

    public function read(Connection $primary, TenantId $tenant, string $resource, int $id, int $maximum): PaymentEventHistory
    {
        $this->context->assertBinding($tenant);
        if (!in_array($resource, ['DEPOSIT', 'WITHDRAWAL'], true) || $id < 1 || $maximum < 1 || $maximum === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected a bounded payment event query.');
        }
        $events = $primary->select(<<<'SQL'
            SELECT id, from_status, to_status, assignment_version, occurred_at, cause, actor_id
            FROM public.transaction_state_events WHERE tenant_id = ? AND resource_type = ? AND resource_id = ?
            ORDER BY id LIMIT ?
            SQL, [$tenant->value, $resource, $id, $maximum + 1], false);
        $this->context->assertBinding($tenant);

        return new PaymentEventHistory(array_values($events), $maximum);
    }
}
