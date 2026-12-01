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
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\JournalAttempt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\RecoveryCandidate;
use Illuminate\Database\Connection;
use LogicException;
use PDO;
use PDOException;
use UnexpectedValueException;

/** Observe one committed journal marker. Ledger effects and retry legality require separate proof. */
final readonly class TenantProviderJournalReader implements JournalFinalityReader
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
        if ($candidate->tenant->value !== $expected->tenant->value || $candidate->integrationId !== $expected->integrationId
            || $candidate->method !== $expected->method) {
            return false;
        }
        $current = $this->observeAttempt($candidate->journalId, $expected);
        return $current !== null && $current->status === $candidate->attempt->status && $current->count === $candidate->attempt->count
            && $current->lastAttemptAt == $candidate->attempt->lastAttemptAt;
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
