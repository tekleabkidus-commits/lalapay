<?php

declare(strict_types=1);

namespace Tests\Fixtures\Provider;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\SQLiteConnection;
use PDO;

/** Synthetic transport records. Only fixture setup/loss injection switches this connection out of read-only mode. */
final class OfflineProviderDatabase
{
    public readonly PDO $pdo;
    public readonly SQLiteConnection $connection;
    public readonly TenantContext $context;
    public readonly TenantId $tenant;
    public readonly TenantReadSnapshot $snapshot;

    public function __construct()
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.provider_operations (
                id INTEGER, tenant_id INTEGER, integration_id INTEGER, operation_type TEXT, transaction_ref TEXT,
                idempotency_key TEXT, payload_hash TEXT, status TEXT, provider_ref TEXT, attempt_count INTEGER, last_attempt_at TEXT,
                created_at TEXT NOT NULL DEFAULT '2026-09-01T00:00:00Z');
            CREATE TABLE public.inbound_provider_callbacks (
                id INTEGER PRIMARY KEY, tenant_id INTEGER, integration_id INTEGER, provider_event_ref TEXT COLLATE NOCASE, event_type TEXT,
                body_digest TEXT, signature_valid BOOLEAN, received_at TEXT, processed_at TEXT, processing_result TEXT,
                UNIQUE(integration_id,provider_event_ref));
            CREATE TABLE public.idempotency_records (
                tenant_id INTEGER, scope_realm TEXT, scope_id TEXT, integration_id INTEGER, api_credential_id INTEGER,
                operation_type TEXT, idempotency_key TEXT COLLATE NOCASE, request_hash TEXT, response_status INTEGER,
                response_body TEXT, expires_at TEXT, created_at TEXT, UNIQUE(scope_realm,scope_id,operation_type,idempotency_key));
            CREATE TABLE public.provider_intents (
                tenant_id INTEGER, integration_id INTEGER, provider_intent_reference TEXT COLLATE NOCASE,
                bound_resource_type TEXT, bound_resource_id INTEGER, UNIQUE(integration_id,provider_intent_reference));
            CREATE TABLE public.outbox_messages (
                id INTEGER PRIMARY KEY, tenant_id INTEGER, event_id TEXT, event_type TEXT, resource_type TEXT, resource_id INTEGER,
                resource_version INTEGER, schema_version INTEGER, status TEXT, attempt_count INTEGER, created_at TEXT,
                available_at TEXT, published_at TEXT);
            PRAGMA query_only=ON;
            SQL);
        $this->connection = new SQLiteConnection($this->pdo);
        $this->context = new TenantContext();
        $this->tenant = $this->context->bind(7);
        $this->snapshot = new TenantReadSnapshot($this->connection, $this->context);
    }

    public function installRoutedDepositSchema(): void
    {
        $this->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            CREATE TABLE public.deposit_requests (tenant_id INTEGER, id INTEGER, integration_id INTEGER, reference TEXT,
                player_ref_id INTEGER, status TEXT, confirmed_amount TEXT, currency TEXT, finalized_at TEXT, provider_finality_ref TEXT, checkout_session_id INTEGER);
            CREATE TABLE public.deposit_assignments (tenant_id INTEGER, deposit_id INTEGER, agent_id INTEGER);
            CREATE TABLE public.agent_float_ledger_entries (tenant_id INTEGER, id INTEGER, float_account_id INTEGER,
                provider_operation_id INTEGER, transaction_reference TEXT, entry_type TEXT, amount TEXT, currency TEXT, reversal_of INTEGER, transfer_id INTEGER, created_at TEXT);
            CREATE TABLE public.float_holds (tenant_id INTEGER, source_type TEXT, source_id INTEGER, float_account_id INTEGER,
                amount TEXT, status TEXT, converted_ledger_entry_id INTEGER);
            CREATE TABLE public.agent_float_accounts (tenant_id INTEGER, id INTEGER, agent_id INTEGER, currency TEXT);
            PRAGMA query_only=ON;
            SQL);
    }

    /** @param list<int|string|null> $values */
    public function store(string $sql, array $values = []): int
    {
        $this->pdo->exec('PRAGMA query_only=OFF');
        try {
            $statement = $this->pdo->prepare($sql);
            $statement->execute($values);
            return $statement->rowCount();
        } finally {
            $this->pdo->exec('PRAGMA query_only=ON');
        }
    }
}
