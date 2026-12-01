<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Application\Contracts\FundingApprovalReader;
use App\Modules\Files\Application\Contracts\FundingProofReader;
use App\Modules\FloatLedger\Application\Contracts\FundingPostingReader;
use App\Modules\FundingRequests\Application\Contracts\FundingLifecycleObservation;
use App\Modules\FundingRequests\Domain\ValueObjects\FundingPayload;
use Closure;
use DateTimeImmutable;
use DomainException;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use JsonException;
use RuntimeException;

/** Reconcile one committed request, its sealed file, prior approvals and permanent Flow 17/18 posting. */
final readonly class FundingLifecycleReader
{
    /**
     * Both policy adapters read the effective historical rule for this subject and instant.
     * @param Closure(Connection,TenantId,int,DateTimeImmutable): bool $permitsAbsentProof
     * @param Closure(Connection,TenantId,int,DateTimeImmutable,Money): bool $singleTopupEligible
     */
    public function __construct(
        private TenantReadSnapshot $snapshot, private FundingProofReader $proofs, private FundingApprovalReader $approvals,
        private FundingPostingReader $ledger, private FundingDigestHistory $digests,
        private Closure $permitsAbsentProof, private Closure $singleTopupEligible,
    ) {}

    public function inspectOnPrimary(
        Connection $db, TenantId $tenant, int $requestId, DateTimeImmutable $asOf, ?int $agentId = null,
    ): ?FundingLifecycleObservation {
        $this->snapshot->assertActive($db, $tenant);
        if ($requestId < 1 || ($agentId !== null && $agentId < 1)) {
            return null;
        }
        $rows = $db->select(<<<'SQL'
            SELECT r.*, (SELECT COUNT(*) FROM public.float_funding_requests x
              WHERE x.tenant_id=r.tenant_id AND x.agent_id=r.agent_id AND x.kind=r.kind
                AND x.status IN ('SUBMITTED','UNDER_REVIEW','APPROVED')) AS open_count,
              EXISTS (SELECT 1 FROM public.float_funding_requests x WHERE x.tenant_id=r.tenant_id AND x.id<>r.id
                AND (x.reference=r.reference OR x.executed_ledger_entry_id=r.executed_ledger_entry_id)) AS conflicting_owner
            FROM public.float_funding_requests r WHERE r.tenant_id=? AND r.id=? LIMIT 2
            SQL, [$tenant->value, $requestId], false);
        if (count($rows) !== 1 || ($agentId !== null && (string) $rows[0]->agent_id !== (string) $agentId)) {
            return null;
        }
        try {
            $observation = $this->reconcile($db, $tenant, $requestId, $rows[0], $asOf);
        } catch (DomainException|InvalidArgumentException|JsonException|RuntimeException) {
            $observation = null;
        }
        $this->snapshot->assertActive($db, $tenant);
        return $observation;
    }

    private function reconcile(
        Connection $db, TenantId $tenant, int $id, \stdClass $r, DateTimeImmutable $asOf,
    ): ?FundingLifecycleObservation {
        $created = StoredInstant::parse($r->created_at);
        $updated = StoredInstant::parse($r->updated_at);
        $deadline = StoredInstant::parse($r->review_sla_at);
        $decided = $r->decided_at === null ? null : StoredInstant::parse($r->decided_at);
        $executed = $r->executed_at === null ? null : StoredInstant::parse($r->executed_at);
        $agent = StoredFundingValue::id($r->agent_id);
        $reviewer = $r->reviewer_id === null ? null : StoredFundingValue::id($r->reviewer_id);
        $decider = $r->decided_by === null ? null : StoredFundingValue::id($r->decided_by);
        $ledgerId = $r->executed_ledger_entry_id === null ? null : StoredFundingValue::id($r->executed_ledger_entry_id);
        $dualId = $r->dual_approval_request_id === null ? null : StoredFundingValue::id($r->dual_approval_request_id);
        $resubmittable = StoredFundingValue::flag($r->rejection_resubmittable);
        $amount = Money::fromWire(['amount' => $r->amount, 'currency' => $r->currency]);
        if (!StoredFundingValue::reference($r->reference) || $created > $updated || $updated > $asOf || $deadline < $created
            || !in_array($r->open_count, [0,1,'0','1'], true) || StoredFundingValue::flag($r->conflicting_owner) !== false
            || ($decided !== null && ($decided < $created || $decided > $updated))
            || ($r->status === 'EXECUTED') !== ($executed !== null) || ($executed !== null) !== ($ledgerId !== null)
            || ($executed !== null && ($executed != $updated || $decided === null || $decided > $executed || $decider === null))
            || ($r->status === 'REJECTED') !== ($resubmittable !== null)
            || ($r->status === 'REJECTED' && (!is_string($r->decision_reason) || trim($r->decision_reason) === '' || $decided === null))
            || ($r->status === 'SUBMITTED' && $reviewer !== null)
            || (in_array($r->status, ['SUBMITTED','UNDER_REVIEW'], true) && ($decider !== null || $decided !== null))
            || !is_string($r->status)
            || ($r->proof_object_key === null) !== ($r->proof_digest === null)
            || ($r->agent_bank_ref !== null && !is_string($r->agent_bank_ref))
            || !is_string($r->kind) || ($r->proof_digest !== null && !is_string($r->proof_digest))) {
            return null;
        }
        $payload = new FundingPayload($r->kind, $amount, $r->agent_bank_ref, $r->proof_digest);
        if ($r->payload_hash !== $payload->hash) {
            return null;
        }
        $proof = null;
        $proofStatus = 'ABSENT';
        if ($r->proof_digest === null) {
            if (!($this->permitsAbsentProof)($db, $tenant, $id, $created)) {
                return null;
            }
        } else {
            if (!is_string($r->proof_object_key) || !$this->digests->isConsistent($db, $tenant, $id, $r->proof_digest, $asOf)) {
                return null;
            }
            $proof = $this->proofs->observe($db, $tenant, $id, $r->proof_object_key, $r->proof_digest, $created, $asOf);
            if ($proof === null || ($proof->quarantinedAt !== null && ($r->status !== 'REJECTED' || $resubmittable !== false
                || $proof->quarantinedAt > $decided))
                || (in_array($r->status, ['UNDER_REVIEW','APPROVED','EXECUTED'], true) && !$proof->passedBy($decided ?? $updated))) {
                return null;
            }
            $proofStatus = $proof->status;
        }
        if ($r->status === 'REJECTED' && $decider === null && $proof?->quarantinedAt === null) {
            return null;
        }
        $attempts = $this->approvals->records($db, $tenant, $id, $dualId);
        $approval = $attempts === null ? null : FundingApprovalHistory::disposition($attempts, $dualId, $r->status,
            $payload->hash, $r->kind === 'CASHOUT', $reviewer, $decider, $created, $updated, $executed, $proof, $asOf);
        if ($approval === null || ($r->status === 'UNDER_REVIEW' && $reviewer === null && $approval !== 'EXPIRED')
            || ($executed !== null && $approval !== 'EXECUTED' && ($r->kind !== 'TOPUP' || $reviewer === null
                || !($this->singleTopupEligible)($db, $tenant, $id, $executed, $amount)))
            || !$this->ledger->agrees($db, $tenant, $agent, $r->reference, $r->kind, $amount, $ledgerId, $decider, $executed)) {
            return null;
        }
        return new FundingLifecycleObservation($r->reference, $r->kind, $amount->toString(), $amount->currency()->value,
            $r->status, $proofStatus, $approval, $ledgerId !== null, $resubmittable, $created, $updated, $deadline);
    }
}
