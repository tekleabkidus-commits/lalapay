<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Diagnostics\DiagnosticContext;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Database\ConnectionInterface;
use Psr\Log\LoggerInterface;

/** Construct explicitly in a qualified disposable-test harness; never bound at normal boot. */
final readonly class RecordFoundationProofHandler
{
    public function __construct(private ConnectionInterface $db, private TenantContext $context, private LoggerInterface $log) {}

    public function handle(RecordFoundationProof $command): ProofResult
    {
        $owner = $this->context->current();
        if ($this->db->transactionLevel() !== 0) { throw new \LogicException('Proof requires a top-level transaction.'); }
        $records = new ProbeRepository($this->db, $this->context);
        $result = $this->db->transaction(function () use ($command, $records, $owner): ProofResult {
            $this->context->assertBinding($owner);
            $record = $records->insert($command);
            (new ProofAuditWriter($this->db, $records))->record($record);
            $this->context->assertBinding($owner);
            (new ProofOutboxWriter($this->db, $records))->record($record, $command->eventId);
            $this->context->assertBinding($owner);
            return new ProofResult($record, $command->eventId);
        }, 1);
        // Commit listeners run after the database has committed and before transaction() returns.
        $this->context->assertBinding($owner);
        $diagnosticFailed = false;
        try {
            $this->log->info('foundation.proof.recorded', ['diagnostic' => DiagnosticContext::foundationProof(
                $result->record->correlationId, $result->record->tenantId)]);
        } catch (\Throwable) {
            $diagnosticFailed = true;
        }
        $this->context->assertBinding($owner);
        if ($diagnosticFailed) {
            throw new ProofCommittedButDiagnosticFailed($result);
        }
        return $result;
    }
}
