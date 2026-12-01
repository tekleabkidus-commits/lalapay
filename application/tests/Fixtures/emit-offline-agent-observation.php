<?php

declare(strict_types=1);

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\AgentHierarchy\Infrastructure\Repositories\HistoricalLineageReader;
use App\Modules\AgentPaymentAccounts\Infrastructure\Repositories\PaymentAccountVersionReader;
use App\Modules\Agents\Application\Queries\AgentCapabilityObservation;
use App\Modules\Agents\Infrastructure\Repositories\TenantAgentStatusReader;
use App\Modules\Tenancy\Infrastructure\Repositories\AdoptedPaymentMethodReader;
use App\Modules\Tenancy\Infrastructure\Repositories\CurrentTenantRepository;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSettingsHistory;
use App\Modules\Authorization\Infrastructure\Repositories\DatabaseTransferApprovalReader;
use App\Modules\Deposits\Infrastructure\Repositories\DepositReservationSource;
use App\Modules\FloatLedger\Infrastructure\Repositories\DatabaseTransferLedgerReader;
use App\Modules\FloatLedger\Infrastructure\Repositories\LedgerReplayRepository;
use App\Modules\FloatTransfers\Infrastructure\Repositories\TransferPairIntegrityRepository;
use App\Modules\ManualDeposits\Infrastructure\Repositories\ManualDepositReservationSource;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use Illuminate\Database\SQLiteConnection;

if (PHP_SAPI !== 'cli') {
    exit(1);
}
require dirname(__DIR__, 2).'/vendor/autoload.php';

// This fixture accepts only named synthetic cases. It cannot open a supplied DSN, path, database or identity.
$tenantId = match ($argv[1] ?? '') {
    'east' => 1, 'west' => 2, default => throw new InvalidArgumentException('Expected east or west.'),
};
$pdo = new PDO('sqlite::memory:');
$pdo->exec(<<<'SQL'
    ATTACH DATABASE ':memory:' AS public;
    CREATE TABLE public.tenants (id INTEGER, public_ref TEXT, name TEXT, status TEXT, operating_currency TEXT);
    CREATE TABLE public.agents (tenant_id INTEGER, id INTEGER, public_ref TEXT, status TEXT);
    CREATE TABLE public.tenant_settings_history (id INTEGER, tenant_id INTEGER, version INTEGER, timezone TEXT,
        effective_from TEXT, deposit_expiry_seconds INTEGER, agent_action_sla_seconds INTEGER, max_reassignments INTEGER);
    CREATE TABLE public.agent_hierarchy_history (id INTEGER, tenant_id INTEGER, agent_id INTEGER, parent_agent_id INTEGER,
        effective_from TEXT, effective_to TEXT);
    CREATE TABLE public.agent_payment_accounts (id INTEGER, tenant_id INTEGER, agent_id INTEGER, payment_method_id INTEGER,
        status TEXT, current_version_id INTEGER);
    CREATE TABLE public.agent_payment_account_versions (id INTEGER, account_id INTEGER, version_no INTEGER);
    CREATE TABLE public.agent_payment_account_approvals (tenant_id INTEGER, account_id INTEGER, requested_version_id INTEGER,
        mode_applied TEXT, status TEXT, decided_by INTEGER, decided_at TEXT);
    CREATE TABLE public.payment_methods_catalog (id INTEGER, code TEXT);
    CREATE TABLE public.tenant_payment_methods (id INTEGER, tenant_id INTEGER, catalog_id INTEGER,
        deposit_enabled INTEGER, withdrawal_enabled INTEGER, maintenance INTEGER);
    INSERT INTO public.tenants VALUES (1,'DEMO-TENANT-001','East example','ACTIVE','ETB'),(2,'DEMO-TENANT-002','West example','SUSPENDED','ETB');
    INSERT INTO public.agents VALUES (1,4,'AG-EXAMPLE','SUSPENDED'),(2,4,'AG-EXAMPLE','RISK_FROZEN'),
        (1,5,'AG-EAST-PARENT','ACTIVE');
    INSERT INTO public.tenant_settings_history VALUES
        (1,1,7,'Africa/Addis_Ababa','2026-11-01 00:00:00.000000+00:00',660,120,4),
        (2,2,3,'UTC','2026-11-01 00:00:00.000000+00:00',420,90,3);
    INSERT INTO public.agent_hierarchy_history VALUES
        (1,1,4,5,'2026-11-01T00:00:00Z',NULL),(2,1,5,NULL,'2026-11-01T00:00:00Z',NULL),
        (3,2,4,NULL,'2026-11-01T00:00:00Z',NULL);
    INSERT INTO public.payment_methods_catalog VALUES (1,'BANK_TRANSFER');
    INSERT INTO public.tenant_payment_methods VALUES (17,1,1,1,0,0),(17,2,1,1,0,0);
    INSERT INTO public.agent_payment_accounts VALUES (101,1,4,17,'ACTIVE',55),(102,2,4,17,'PENDING_APPROVAL',56);
    INSERT INTO public.agent_payment_account_versions VALUES (55,101,2),(56,102,1);
    INSERT INTO public.agent_payment_account_approvals VALUES
        (1,101,55,'ADMIN_APPROVAL_REQUIRED','APPROVED',7,'2026-11-02T00:00:00Z');
    SQL);
$pdo->exec(file_get_contents(__DIR__.'/offline-agent-financial.sql'));
$pdo->exec('PRAGMA query_only=ON');
$db = new SQLiteConnection($pdo);
$context = new TenantContext();
$binding = $context->bind($tenantId);
$snapshot = new TenantReadSnapshot($db, $context);
$at = new DateTimeImmutable('2026-12-01T00:00:00Z');
$tenant = (new CurrentTenantRepository($db, $context))->current();
$settings = (new TenantSettingsHistory($db, $context))->at($at);
if (($argv[2] ?? 'agent') === 'company') {
    if ($tenant === null || $settings === null) {
        throw new UnexpectedValueException('Required fixture company observation unavailable.');
    }
    echo json_encode([
        'source' => 'offline-company-sqlite-v1', 'realm' => 'saas', 'operator' => 'local-company-reviewer',
        'session' => 'offline-company-session', 'revision' => 'local-1', 'observedAt' => $at->format('Y-m-d\TH:i:s\Z'),
        'ref' => $tenant->publicRef, 'name' => $tenant->name, 'status' => $tenant->status->value,
        'currency' => $tenant->operatingCurrency, 'timezone' => $settings->timezone->getName(),
    ], JSON_THROW_ON_ERROR)."\n";
    exit;
}
$profiles = new TenantAgentStatusReader($db, $context);
$profile = $profiles->profile($binding, 4);
if ($tenant === null || $profile === null) {
    throw new UnexpectedValueException('Required fixture identity unavailable.');
}
$chain = (new HistoricalLineageReader($snapshot))->at($profile->agentId, $at, 20);
$references = [];
foreach ($chain as $link) {
    $party = $profiles->profile($binding, $link->agentId);
    if ($party === null) {
        throw new UnexpectedValueException('Missing public reference in lineage.');
    }
    $references[] = $party->publicReference;
}
$method = (new AdoptedPaymentMethodReader($db, $context))->find(17);
$version = $method === null ? null : (new PaymentAccountVersionReader($snapshot))->manualActiveVersion($profile->agentId, $method->id);
// Resolve only the selected agent's ETB account before consulting the account-scoped integrity reader.
$owned = $db->select('SELECT id FROM public.agent_float_accounts WHERE tenant_id=? AND agent_id=? AND currency=? LIMIT 2',
    [$binding->value, $profile->agentId, 'ETB'], false);
$balance = count($owned) === 1 ? (new LedgerReplayRepository($db, $context))->inspectAccount((int) $owned[0]->id, 20, 20,
    new DepositReservationSource($context), new ManualDepositReservationSource($context))->balance : null;
$pairs = (new TransferPairIntegrityRepository($snapshot, new DatabaseTransferLedgerReader($context),
    new DatabaseTransferApprovalReader($context), 'float_transfer'))->inspect(20);
$journal = (new TenantProviderJournalReader($db, $context))->observe(1, new FinancialProviderIntent($binding, 3,
    FinancialAdapterMethod::Credit, 'offline-reference', 'offline-key', 'offline-hash'));
$context->assertBinding($binding);
echo json_encode([
    'source' => 'offline-sqlite-v1',
    'scope' => ['tenant' => $tenant->publicRef, 'staff' => 'local-reviewer', 'session' => 'offline-session',
        'agent' => $profile->publicReference, 'revision' => 1, 'asOf' => $at->format('Y-m-d\TH:i:s\Z')],
    'status' => $profile->status->value,
    'capabilities' => AgentCapabilityObservation::forStatus($profile->status),
    'lineage' => $references === [] ? null : $references,
    'paymentVersion' => $version === null ? null : ['method' => $method->catalogCode, 'number' => $version->versionNumber],
    'float' => $balance === null ? null : ['currency' => 'ETB', 'ledger_balance' => $balance->ledgerBalance->toString(),
        'routing_exposure' => $balance->activeExposure->toString(), 'hard_hold' => $balance->activeHolds->toString(),
        'available_float' => $balance->available->toString()],
    'tenantTransferPairs' => $pairs->name,
    'providerJournal' => $journal?->value,
    'settings' => $settings === null ? null : ['currency' => $tenant->operatingCurrency, 'version' => $settings->version,
        'effectiveFrom' => $settings->effectiveFrom->setTimezone(new DateTimeZone('UTC'))->format('Y-m-d\TH:i:s.u\Z'),
        'timezone' => $settings->timezone->getName(), 'depositExpirySeconds' => $settings->depositExpirySeconds],
], JSON_THROW_ON_ERROR)."\n";
