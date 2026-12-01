<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalFinality;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalFinalityReader;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use App\Modules\ProviderIntegrations\Application\Contracts\WithdrawalJournalPath;
use App\Modules\ProviderIntegrations\Application\Contracts\WithdrawalJournalReader;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as Method;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\JournalAttempt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\RecoveryCandidate;
use Illuminate\Database\Connection;
use DateTimeImmutable;
use LogicException;
use PDO;
use PDOException;
use UnexpectedValueException;

/** Observe one committed journal marker. Ledger effects and retry legality require separate proof. */
final readonly class TenantProviderJournalReader implements JournalFinalityReader, WithdrawalJournalReader
{
    public function __construct(private Connection $primary, private TenantContext $context) {}

    public function observe(int $journalId, FinancialProviderIntent $expected): ?ProviderJournalStatus
    {
        $this->context->assertBinding($expected->tenant);
        if ($journalId < 1) {
            return null;
        }

        try {
            return (new TenantReadSnapshot($this->primary, $this->context))->run(
                static function (Connection $connection, TenantId $binding) use ($expected, $journalId): ?ProviderJournalStatus {
                    return self::readMarker($connection, $binding, $journalId, $expected)['status'] ?? null;
                },
            );
        } catch (PDOException|LogicException) {
            $this->context->assertBinding($expected->tenant);
            return null;
        }
    }

    public function observeAttempt(int $journalId, FinancialProviderIntent $expected): ?JournalAttempt
    {
        $this->context->assertBinding($expected->tenant);
        if ($journalId < 1) {
            return null;
        }

        return (new TenantReadSnapshot($this->primary, $this->context))->run(
            fn (Connection $db, TenantId $binding): ?JournalAttempt => $this->finality($db, $binding, $journalId, $expected, null)?->attempt,
        );
    }

    /** Compare a potentially stale scan with the current bound immutable intent and all attempt markers. */
    public function stillMatches(RecoveryCandidate $candidate, FinancialProviderIntent $expected): bool
    {
        $this->context->assertBinding($expected->tenant);
        if ($candidate->tenant !== $expected->tenant || $candidate->integrationId !== $expected->integrationId
            || $candidate->method !== $expected->method) {
            return false;
        }
        return (new TenantReadSnapshot($this->primary, $this->context))->run(function (Connection $db, TenantId $binding) use ($candidate, $expected): bool {
            $current = $this->finality($db, $binding, $candidate->journalId, $expected, null)?->attempt;
            if ($current === null || $current->status !== $candidate->attempt->status
                || $current->count !== $candidate->attempt->count || $current->lastAttemptAt != $candidate->attempt->lastAttemptAt) {
                return false;
            }
            $row = $db->selectOne('SELECT created_at FROM public.provider_operations WHERE tenant_id = ? AND integration_id = ? AND id = ?',
                [$binding->value, $expected->integrationId, $candidate->journalId], false);
            $createdAt = StoredInstant::tryParse($row?->created_at);
            return $createdAt !== null && $createdAt == $candidate->createdAt
                && ($current->lastAttemptAt === null || $current->lastAttemptAt >= $createdAt);
        });
    }

    public function finality(Connection $db, TenantId $tenant, int $journalId, JournalIntent $expected, ?string $resourceFinalityRef): ?JournalFinality
    {
        $this->context->assertBinding($tenant);
        if (!$expected instanceof FinancialProviderIntent) {
            throw new LogicException('Provider journal comparisons require the immutable owner intent.');
        }
        if ($db !== $this->primary || $tenant !== $expected->tenant || $db->transactionLevel() !== 1 || !$db->getPdo()->inTransaction()) {
            throw new LogicException('Provider finality requires its current primary tenant snapshot.');
        }
        $marker = self::readMarker($db, $tenant, $journalId, $expected);
        if ($marker === null) {
            return null;
        }
        $row = $db->selectOne(
            'SELECT attempt_count, last_attempt_at FROM public.provider_operations WHERE tenant_id = ? AND integration_id = ? AND id = ?',
            [$tenant->value, $expected->integrationId, $journalId], false,
        );
        $count = $row?->attempt_count;
        if (!is_int($count) && (!is_string($count) || (string) (int) $count !== $count)) {
            throw new UnexpectedValueException('Invalid provider attempt count.');
        }
        $attempt = new JournalAttempt($marker['status'], (int) $count,
            $row->last_attempt_at === null ? null : StoredInstant::parse($row->last_attempt_at));
        $this->context->assertBinding($tenant);
        return new JournalFinality($attempt, $marker['status'] === ProviderJournalStatus::Success
            && $resourceFinalityRef !== null && $marker['reference'] === $resourceFinalityRef);
    }

    public function initialHoldMatches(Connection $db, TenantId $tenant, int $journalId, JournalIntent $intent,
        string $reference, string $holdReference, DateTimeImmutable $createdAt, DateTimeImmutable $pendingAt, DateTimeImmutable $heldAt): bool
    {
        if (!$intent instanceof FinancialProviderIntent || $intent->method !== Method::Hold || !$intent->hasTransactionReference($reference)) {
            return false;
        }
        $hold = $this->finality($db,$tenant,$journalId,$intent,$holdReference);
        if (!$hold || !$hold->matchesResourceFinalityRef || !$hold->succeededBy($heldAt) || $hold->lastAttemptAt() < $pendingAt) {
            return false;
        }
        // A release/refund/confirmation or competing hold cannot coexist with the original waiting observation.
        $rows = $db->select('SELECT id, created_at FROM public.provider_operations
            WHERE tenant_id=? AND integration_id=? AND transaction_ref=? LIMIT 2',[$tenant->value,$intent->integration(),$reference],false);
        $inserted = count($rows) === 1 ? StoredInstant::tryParse($rows[0]->created_at) : null;
        return $inserted !== null && (string) $rows[0]->id === (string) $journalId && $inserted >= $createdAt && $inserted <= $pendingAt;
    }

    /** Read the hold and follow-up operation from the same tenant/integration. Additional attempts with another
     * journal identity require a separately corroborated recovery path. */
    public function withdrawalPath(Connection $db, TenantId $tenant, int $journalId, JournalIntent $intent,
        string $reference, string $holdReference, ?string $finalityReference, ?int $priorId = null, ?JournalIntent $priorIntent = null): ?WithdrawalJournalPath
    {
        if (!$intent instanceof FinancialProviderIntent || !$intent->hasTransactionReference($reference)
            || !in_array($intent->method, [Method::Confirm, Method::Release, Method::Refund], true)) {
            return null;
        }
        $priorFailureAt = null;
        if ($priorId !== null || $priorIntent !== null) {
            if ($priorId === null || $priorIntent === null || $priorId === $journalId || $intent->method === Method::Confirm
                || !$priorIntent->isWithdrawalConfirmation() || $priorIntent->tenantBinding() !== $tenant
                || $priorIntent->integration() !== $intent->integration() || !$priorIntent->hasTransactionReference($reference)) {
                return null;
            }
            $failure = $this->finality($db,$tenant,$priorId,$priorIntent,null);
            if (!$failure?->isFailed() || ($priorFailureAt = $failure->lastAttemptAt()) === null) {
                return null;
            }
        }
        $action = $this->finality($db, $tenant, $journalId, $intent, $finalityReference);
        if ($action === null) {
            return null;
        }
        $rows = $db->select(<<<'SQL'
            SELECT id, operation_type, transaction_ref, idempotency_key, payload_hash, status, provider_ref, attempt_count, last_attempt_at, created_at
            FROM public.provider_operations WHERE tenant_id=? AND integration_id=? AND transaction_ref=?
              AND operation_type IN ('holdWithdrawal','confirmWithdrawal','releaseWithdrawal','refundWithdrawal')
            ORDER BY id LIMIT 4
            SQL, [$tenant->value,$intent->integrationId,$reference], false);
        $this->context->assertBinding($tenant);
        if (count($rows) !== ($priorId === null ? 2 : 3)) {
            return null;
        }
        $holds = array_values(array_filter($rows, static fn ($r) => $r->operation_type === Method::Hold->value));
        $actions = array_values(array_filter($rows, static fn ($r) => (string) $r->id === (string) $journalId
            && $r->operation_type === $intent->method->value));
        $hold = $holds[0] ?? null;
        if (count($holds) !== 1 || count($actions) !== 1 || !$hold || $hold->status !== 'SUCCESS' || $hold->transaction_ref !== $reference
            || !is_string($hold->idempotency_key) || trim($hold->idempotency_key) === '' || !is_string($hold->payload_hash) || trim($hold->payload_hash) === ''
            || !is_string($hold->provider_ref) || $hold->provider_ref !== $holdReference || trim($holdReference) === ''
            || filter_var($hold->attempt_count, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]) === false) {
            return null;
        }
        $holdId = filter_var($hold->id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]);
        $attempt = StoredInstant::tryParse($hold->last_attempt_at);
        $holdCreated = StoredInstant::tryParse($hold->created_at);
        $actionCreated = StoredInstant::tryParse($actions[0]->created_at);
        $priorCreated = null;
        if ($priorId !== null) {
            $priorRows = array_values(array_filter($rows, static fn ($r) => (string) $r->id === (string) $priorId && $r->operation_type === Method::Confirm->value));
            if (count($priorRows) !== 1 || ($priorCreated = StoredInstant::tryParse($priorRows[0]->created_at)) === null) {
                return null;
            }
        }
        return $holdId === false || $holdId === $journalId || $holdId === $priorId || !$attempt || !$holdCreated || !$actionCreated ? null
            : new WithdrawalJournalPath($holdId,$holdCreated,$attempt,$actionCreated,$action,$intent->method !== Method::Confirm,$priorFailureAt,$priorCreated);
    }

    /** @return array{status: ProviderJournalStatus, reference: ?string}|null */
    private static function readMarker(Connection $connection, TenantId $binding, int $journalId, FinancialProviderIntent $expected): ?array
    {
        $statement = $connection->getPdo()->prepare(<<<'SQL'
            SELECT operation_type, transaction_ref, idempotency_key, payload_hash, status, provider_ref
            FROM public.provider_operations
            WHERE tenant_id = ? AND integration_id = ? AND id = ?
            LIMIT 2
            SQL);
        $statement->execute([$binding->value, $expected->integrationId, $journalId]);
        try {
            $row = $statement->fetch(PDO::FETCH_ASSOC);
            if ($row === false || $statement->fetch(PDO::FETCH_ASSOC) !== false
                || $row['operation_type'] !== $expected->method->value || !is_string($row['status'])
                || !is_string($row['transaction_ref']) || !is_string($row['idempotency_key'])
                || !is_string($row['payload_hash']) || !$expected->matchesStoredContent(
                    $row['transaction_ref'], $row['idempotency_key'], $row['payload_hash'],
                )) {
                return null;
            }
            $status = ProviderJournalStatus::tryFrom($row['status']);
            if ($status === ProviderJournalStatus::Success
                && (!is_string($row['provider_ref']) || trim($row['provider_ref']) === '')) {
                return null;
            }

            return $status === null ? null : ['status' => $status, 'reference' => is_string($row['provider_ref']) ? $row['provider_ref'] : null];
        } finally {
            $statement->closeCursor();
        }
    }
}
