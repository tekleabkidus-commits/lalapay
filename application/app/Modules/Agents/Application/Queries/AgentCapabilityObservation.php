<?php

declare(strict_types=1);

namespace App\Modules\Agents\Application\Queries;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Agents\Domain\Rules\AgentCapabilityGate;
use App\Modules\Agents\Domain\ValueObjects\AgentCapability;
use App\Modules\Agents\Domain\ValueObjects\AgentStatus;
use App\Modules\Agents\Domain\ValueObjects\LifecycleDisposition;
use App\Modules\Agents\Infrastructure\Repositories\TenantAgentStatusReader;

/** Lifecycle contribution to the existing staff view. Attaching an authorized staff/session scope belongs to the caller. */
final readonly class AgentCapabilityObservation
{
    public function __construct(private TenantAgentStatusReader $statuses) {}

    /** @return array<string, 'conditional'|'restricted'>|null */
    public function forAgent(TenantId $binding, int $agentId): ?array
    {
        $status = $this->statuses->observe($binding, $agentId);
        return $status === null ? null : self::forStatus($status);
    }

    /** @return array<string, 'conditional'|'restricted'> */
    public static function forStatus(AgentStatus $status): array
    {
        $assessments = [];
        foreach ([
            'depositRouting' => AgentCapability::NewDepositRouting,
            'withdrawalAssignment' => AgentCapability::NewWithdrawalAssignment,
            'submittedDeposit' => AgentCapability::SubmittedDeposit,
            'processingWithdrawal' => AgentCapability::ProcessingWithdrawal,
            'manualDeposit' => AgentCapability::CreateManualDeposit,
            'topupRequest' => AgentCapability::SubmitTopUpRequest,
            'cashoutRequest' => AgentCapability::SubmitCashOutRequest,
            'childTransfer' => AgentCapability::SendParentTransfer,
        ] as $key => $action) {
            $assessments[$key] = match (AgentCapabilityGate::disposition($status, $action)) {
                LifecycleDisposition::SubjectToFlowGuards, LifecycleDisposition::ExistingWorkOnly => 'conditional',
                default => 'restricted',
            };
        }
        return $assessments;
    }
}
