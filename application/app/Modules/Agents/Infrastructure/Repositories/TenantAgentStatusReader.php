<?php

declare(strict_types=1);

namespace App\Modules\Agents\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Agents\Domain\ValueObjects\AgentStatus;
use Illuminate\Database\Connection;
use LogicException;
use PDOException;

/** A point-in-time observation for an already resolved tenant/agent. No actor or action authority. */
final readonly class TenantAgentStatusReader
{
    public function __construct(private Connection $primary, private TenantContext $context) {}

    public function observe(TenantId $binding, int $agentId): ?AgentStatus
    {
        $this->context->assertBinding($binding);
        if ($agentId < 1) {
            return null;
        }

        try {
            return (new TenantReadSnapshot($this->primary, $this->context))->run(
                static function (Connection $connection, TenantId $tenant) use ($agentId): ?AgentStatus {
                    $rows = $connection->select(
                        'SELECT status FROM public.agents WHERE tenant_id = ? AND id = ? LIMIT 2',
                        [$tenant->value, $agentId],
                        false,
                    );
                    if (count($rows) !== 1 || !is_string($rows[0]->status)) {
                        return null;
                    }

                    return AgentStatus::tryFrom($rows[0]->status);
                },
            );
        } catch (PDOException|LogicException) {
            $this->context->assertBinding($binding);
            return null;
        }
    }
}
