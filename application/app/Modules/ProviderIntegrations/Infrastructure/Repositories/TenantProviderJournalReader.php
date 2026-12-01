<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus;
use Illuminate\Database\Connection;
use LogicException;
use PDO;
use PDOException;

/** Observe one committed journal marker. Ledger effects and retry legality require separate proof. */
final readonly class TenantProviderJournalReader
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

                        return $status;
                    } finally {
                        $statement->closeCursor();
                    }
                },
            );
        } catch (PDOException|LogicException) {
            $this->context->assertBinding($expected->tenant);
            return null;
        }
    }
}
