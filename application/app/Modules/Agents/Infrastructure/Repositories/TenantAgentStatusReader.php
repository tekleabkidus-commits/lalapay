<?php

declare(strict_types=1);

namespace App\Modules\Agents\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Agents\Domain\ValueObjects\AgentProfileObservation;
use App\Modules\Agents\Domain\ValueObjects\AgentStatus;
use App\Modules\Agents\Application\Contracts\DepositLifecycleRead;
use App\Modules\Agents\Domain\Rules\AgentCapabilityGate;
use App\Modules\Agents\Domain\ValueObjects\AgentCapability;
use App\Modules\Agents\Domain\ValueObjects\LifecycleDisposition;
use Illuminate\Database\Connection;
use LogicException;
use PDOException;

/** A point-in-time observation for an already resolved tenant/agent. No actor or action authority. */
final readonly class TenantAgentStatusReader implements DepositLifecycleRead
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
                fn (Connection $primary, TenantId $tenant): ?AgentStatus => $this->status($primary, $tenant, $agentId),
            );
        } catch (PDOException|LogicException) {
            $this->context->assertBinding($binding);
            return null;
        }
    }

    public function permitsNewDeposit(Connection $primary, TenantId $tenant, int $agentId): bool
    {
        $status = $this->status($primary, $tenant, $agentId);
        return $status !== null && AgentCapabilityGate::disposition($status, AgentCapability::NewDepositRouting)
            === LifecycleDisposition::SubjectToFlowGuards;
    }

    private function status(Connection $primary, TenantId $tenant, int $agentId): ?AgentStatus
    {
        $this->context->assertBinding($tenant);
        if ($primary !== $this->primary || $agentId < 1) {
            return null;
        }
        $rows = $primary->select('SELECT status FROM public.agents WHERE tenant_id = ? AND id = ? LIMIT 2',
            [$tenant->value, $agentId], false);
        $this->context->assertBinding($tenant);
        return count($rows) === 1 && is_string($rows[0]->status) ? AgentStatus::tryFrom($rows[0]->status) : null;
    }

    public function profile(TenantId $binding, int $agentId): ?AgentProfileObservation
    {
        $this->context->assertBinding($binding);
        if ($agentId < 1) {
            return null;
        }
        return (new TenantReadSnapshot($this->primary, $this->context))->run(
            fn (Connection $primary, TenantId $tenant): ?AgentProfileObservation => $this->profileOnPrimary($primary, $tenant, $agentId)
        );
    }

    public function profileOnPrimary(Connection $db, TenantId $tenant, int $agentId): ?AgentProfileObservation
    {
        $this->context->assertBinding($tenant);
        if ($db !== $this->primary || $agentId < 1 || $db->transactionLevel() !== 1 || !$db->getPdo()->inTransaction()) {
            return null;
        }
        $rows = $db->select(<<<'SQL'
            SELECT a.public_ref, a.status FROM public.agents a
            WHERE a.tenant_id = ? AND a.id = ?
              AND NOT EXISTS (SELECT 1 FROM public.agents other
                WHERE other.tenant_id = a.tenant_id AND other.public_ref = a.public_ref AND other.id <> a.id)
            LIMIT 2
            SQL, [$tenant->value, $agentId], false);
        if (count($rows) !== 1 || !is_string($rows[0]->public_ref) || trim($rows[0]->public_ref) === ''
            || !is_string($rows[0]->status)) {
            return null;
        }
        $status = AgentStatus::tryFrom($rows[0]->status);
        return $status === null ? null : new AgentProfileObservation($tenant, $agentId, $rows[0]->public_ref, $status);
    }
}
