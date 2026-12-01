<?php

declare(strict_types=1);

use App\Modules\CustomizedDeposits\Infrastructure\Repositories\ReceiptCustomizationReader;
use App\Modules\Deposits\Infrastructure\Repositories\PlayerDepositReceiptReader;
use App\Modules\Deposits\Infrastructure\Repositories\PlayerDepositWindowReader;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedDepositTimelineReader;
use App\Modules\Audit\Infrastructure\Repositories\RecordedPaymentEventReader;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedCreditReconciliation;
use App\Modules\FloatLedger\Infrastructure\Repositories\RoutedDepositDebitReader;
use App\Kernel\Shared\Money\Money;
use App\Modules\Deposits\Infrastructure\Repositories\AgentPendingDepositReader;
use App\Modules\FeatureToggles\Infrastructure\Repositories\DatabaseFeatureGate;
use App\Modules\FeatureToggles\Application\Contracts\FeatureDependencies;
use App\Modules\FeatureToggles\Application\Contracts\FeatureKey;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Clock\StoredInstant;
use App\Modules\Reporting\Infrastructure\Repositories\StoredDayWindowReader;
use App\Modules\CustomizedDeposits\Infrastructure\Repositories\DepositCapHistoryReader;
use App\Modules\Deposits\Infrastructure\Repositories\DepositDailyUsageReader;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Deposits\Infrastructure\Repositories\DepositCheckoutReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\ProtectedReasonSeedReader;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCheckoutReader;
use App\Modules\Iframe\Infrastructure\Repositories\CheckoutStatusReader;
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
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSeedVerificationReader;
use App\Providers\OfflineTenantOnboardingServiceProvider;
use Illuminate\Database\Connection;
use Illuminate\Foundation\Application;
use Illuminate\Database\SQLiteConnection;

if (PHP_SAPI !== 'cli') {
    exit(1);
}
require dirname(__DIR__, 2).'/vendor/autoload.php';

// This fixture accepts only named synthetic cases. It cannot open a supplied DSN, path, database or identity.
$surface = $argv[2] ?? 'agent';
if (!in_array($surface, ['agent', 'company', 'self', 'player-deposit', 'player-withdrawal'], true)) {
    throw new InvalidArgumentException('Unknown offline surface.');
}
$tenantId = match ($argv[1] ?? '') {
    'east' => 1, 'west' => 2, default => throw new InvalidArgumentException('Expected east or west.'),
};
$selectedWithdrawal = $argv[3] ?? '';
if (str_starts_with($selectedWithdrawal,'funding-')) {
    $produce = require __DIR__.'/emit-offline-funding-observation.php';
    echo json_encode($produce($argv[1],$surface,substr($selectedWithdrawal,8)),JSON_THROW_ON_ERROR)."\n";
    exit;
}
if (in_array($selectedWithdrawal,['held','paid','claimed','cancelled-agent','cancelled-player','cancelled-destination','refunded-agent','restoration','recovery','exception','lapsed-unpaid'],true)) {
    if (!in_array($surface,['player-withdrawal','self','agent'],true)) {
        throw new InvalidArgumentException('This surface has no individual withdrawal scope.');
    }
    $produce = require __DIR__.'/emit-offline-withdrawal-disposition.php';
    echo json_encode($produce($argv[1],$surface,$selectedWithdrawal),JSON_THROW_ON_ERROR)."\n";
    exit;
}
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
if ($surface === 'company') {
    $pdo->exec(file_get_contents(__DIR__.'/offline-onboarding.sql'));
} elseif ($surface === 'agent') {
    $pdo->exec(file_get_contents(__DIR__.'/offline-deposit-cap.sql'));
}
if (in_array($surface, ['company','agent'], true)) {
    $pdo->exec(file_get_contents(__DIR__.'/offline-tenant-feature.sql'));
}
if (in_array($surface, ['agent','self'], true)) {
    $pdo->exec(file_get_contents(__DIR__.'/offline-pending-work.sql'));
}
$at = new DateTimeImmutable('2026-12-01T00:00:00Z');
if (str_starts_with($surface, 'player-')) {
    $pdo->exec(file_get_contents(__DIR__.'/offline-checkout.sql'));
    $exampleState = $argv[3] ?? 'status';
    if (!in_array($exampleState, ['status','receipt','submitted','expired','not-found'], true) || ($exampleState !== 'status' && $surface !== 'player-deposit')) {
        throw new InvalidArgumentException('Unknown player observation.');
    }
    if ($exampleState === 'receipt') {
        $pdo->exec(file_get_contents(__DIR__.'/offline-checkout-receipt.sql'));
    }
    if (in_array($exampleState,['submitted','expired','not-found'],true)) {
        $pdo->exec(file_get_contents(__DIR__.'/offline-checkout-window.sql'));
        if ($exampleState !== 'submitted') {
            $pdo->exec(file_get_contents(__DIR__.'/offline-checkout-window-'.$exampleState.'.sql'));
        }
    }
    $seed = $pdo->prepare("INSERT INTO public.checkout_sessions VALUES (?,?,?,?,?,'CONSUMED','ETB',?,?,?)");
    foreach (['east' => 1, 'west' => 2] as $example => $owner) {
        foreach (['DEPOSIT' => 1, 'WITHDRAWAL' => 2] as $direction => $number) {
            $seed->execute([$owner * 100 + $number, $owner, $owner + 2, 5, $direction,
                '2026-11-30T23:45:00Z', '2026-12-01T00:05:00Z', hash('sha256', "$example/$direction")]);
        }
    }
    $pdo->exec('PRAGMA query_only=ON');
    // Named examples select a synthetic credential, independent of the browser's expected read scope.
    $direction = $surface === 'player-deposit' ? 'DEPOSIT' : 'WITHDRAWAL';
    $hash = hash('sha256', $argv[1].'/'.$direction);
    $lookup = $pdo->prepare('SELECT id, tenant_id FROM public.checkout_sessions WHERE session_token_hash = ? LIMIT 2');
    $lookup->execute([$hash]);
    $rows = $lookup->fetchAll(PDO::FETCH_OBJ);
    if (count($rows) !== 1) {
        echo "null\n";
        exit;
    }
    $db = new SQLiteConnection($pdo);
    $context = new TenantContext();
    $context->bind((int) $rows[0]->tenant_id);
    $tenant = (new CurrentTenantRepository($db, $context))->current();
    $snapshot = new TenantReadSnapshot($db, $context);
    $credits = new RoutedCreditReconciliation($snapshot, new TenantProviderJournalReader($db, $context), new RoutedDepositDebitReader($context));
    $methods = new AdoptedPaymentMethodReader($db, $context);
    $receipt = new PlayerDepositReceiptReader($snapshot, $credits, static fn ($primary, $bound, $methodId) =>
        $methods->find($methodId)?->catalogCode, (new ReceiptCustomizationReader($snapshot))->matches(...));
    // Expected original intent identity is supplied from a separate synthetic Phase-A input, never copied from the result row.
    $attest = static function ($primary, $bound, $sessionId, $row, $cutoff) use ($receipt): ?array {
        $intent = new FinancialProviderIntent($bound, 3, FinancialAdapterMethod::Credit, 'DP-EXAMPLE-A',
            'expected-receipt-key', 'expected-receipt-payload');
        return $receipt->forSession($primary, $bound, $sessionId, (int) $row->id, (int) $row->player_ref_id,
            Money::fromWire(['amount'=>$row->amount, 'currency'=>$row->currency]),
            Money::fromWire(['amount'=>'125.31','currency'=>'ETB']), 22, $intent, $cutoff);
    };
    $window = new PlayerDepositWindowReader($snapshot,new RoutedDepositTimelineReader($snapshot,new RecordedPaymentEventReader($context)),
        require __DIR__.'/offline-checkout-window.php',require __DIR__.'/offline-checkout-window-funds.php');
    $observed = (new CheckoutStatusReader($snapshot, (new DepositCheckoutReader($context))->forSession(...),
        (new WithdrawalCheckoutReader($context))->forSession(...), $attest,$window->forSession(...)))->observe((int) $rows[0]->id, $hash, $at);
    echo json_encode($tenant === null || $observed === null ? null : [
        'source' => 'offline-checkout-v1', 'realm' => 'player', 'scope' => ['tenant' => $tenant->publicRef,
            'session' => 'local-'.$argv[1].'-'.$surface.($exampleState === 'status' ? '' : '-'.$exampleState), 'direction' => $observed['direction'], 'revision' => 1,
            'asOf' => $at->format('Y-m-d\TH:i:s\Z')],
        ...array_intersect_key($observed, array_flip(['status', 'requested', 'currency', 'credited', 'method', 'submittedAt', 'publicReference'])),
    ], JSON_THROW_ON_ERROR)."\n";
    exit;
}
$pdo->exec('PRAGMA query_only=ON');
$db = new SQLiteConnection($pdo);
$context = new TenantContext();
$binding = $context->bind($tenantId);
$snapshot = new TenantReadSnapshot($db, $context);
$tenant = (new CurrentTenantRepository($db, $context))->current();
$settings = (new TenantSettingsHistory($db, $context))->at($at);
$cancelFeature = null;
if ($surface === 'company' || $surface === 'agent') {
    $dependencies = new class implements FeatureDependencies {
        public function metFor(TenantId $tenant, FeatureKey $key, ?int $agentId): bool { return false; }
    };
    $features = new DatabaseFeatureGate($db,$context,$dependencies);
    $cancelFeature = $features->playerCancellationConfiguration();
}
if ($surface === 'company') {
    if ($tenant === null || $settings === null) {
        throw new UnexpectedValueException('Required fixture company observation unavailable.');
    }
    $app = new Application();
    $app->instance(Connection::class, $db);
    $app->instance(TenantContext::class, $context);
    $app->instance(TenantSeedIntent::class, new TenantSeedIntent($binding, 'original-onboarding', '1', methodCodes: ['BANK_TRANSFER']));
    $app->register(OfflineTenantOnboardingServiceProvider::class);
    $check = $app->make(TenantSeedVerificationReader::class)->inspect();
    $groups = [];
    foreach (SeedObservation::cases() as $state) {
        foreach ($check->groupsWith($state) as $group) {
            $groups[$group->name] = $state->name;
        }
    }
    echo json_encode([
        'source' => 'offline-company-sqlite-v1', 'realm' => 'saas', 'operator' => 'local-company-reviewer',
        'session' => 'offline-company-session', 'revision' => 'local-1', 'observedAt' => $at->format('Y-m-d\TH:i:s\Z'),
        'fundingConfiguration'=>$features->fundingConfiguration(),
        'cancellationReasonVersions' => $snapshot->run(fn ($primary, $tenant) => (new ProtectedReasonSeedReader($context))->cancellationVersions($primary, $tenant)),
        'ref' => $tenant->publicRef, 'name' => $tenant->name, 'status' => $tenant->status->value,
        'currency' => $tenant->operatingCurrency, 'timezone' => $settings->timezone->getName(), 'seedChecks' => $groups, 'withdrawalCancelFeature' => $cancelFeature,
    ], JSON_THROW_ON_ERROR)."\n";
    exit;
}
$profiles = new TenantAgentStatusReader($db, $context);
$profile = $profiles->profile($binding, 4);
if ($tenant === null || $profile === null) {
    throw new UnexpectedValueException('Required fixture identity unavailable.');
}
if ($surface === 'self' && !in_array($profile->status->value, ['ACTIVE', 'SUSPENDED'], true)) {
    echo "null\n";
    exit;
}
$method = (new AdoptedPaymentMethodReader($db, $context))->find(17);
$version = $method === null ? null : (new PaymentAccountVersionReader($snapshot))->manualActiveVersion($profile->agentId, $method->id);
// Resolve only the selected agent's ETB account before consulting the account-scoped integrity reader.
$owned = $db->select('SELECT id FROM public.agent_float_accounts WHERE tenant_id=? AND agent_id=? AND currency=? LIMIT 2',
    [$binding->value, $profile->agentId, 'ETB'], false);
$balance = count($owned) === 1 ? (new LedgerReplayRepository($db, $context))->inspectAccount((int) $owned[0]->id, 20, 20,
    new DepositReservationSource($context), new ManualDepositReservationSource($context))->balance : null;
$amounts = $balance === null ? null : ['currency' => 'ETB', 'ledger_balance' => $balance->ledgerBalance->toString(),
    'routing_exposure' => $balance->activeExposure->toString(), 'hard_hold' => $balance->activeHolds->toString(),
    'available_float' => $balance->available->toString()];
$pendingDeposits = (new AgentPendingDepositReader($snapshot))->read($profile->agentId, $at, 20);
$paymentVersion = $version === null ? null : ['method' => $method->catalogCode, 'number' => $version->versionNumber];
if ($surface === 'self') {
    // This fixture's principal owns agent 4. The CLI never accepts a selected agent or an account identifier.
    $legs = $amounts === null ? null : (require __DIR__.'/offline-own-transfer-legs.php')($db, $binding,
        $profile->agentId, (int) $owned[0]->id, $at);
    $context->assertBinding($binding);
    echo json_encode(['source' => 'offline-agent-self-v1', 'realm' => 'agent',
        'scope' => ['tenant' => $tenant->publicRef, 'agent' => $profile->publicReference,
            'session' => 'local-agent-session', 'account' => 'own-etb-account', 'revision' => 1,
            'asOf' => $at->format('Y-m-d\TH:i:s\Z')],
        'lifecycle' => $profile->status->value, 'float' => $amounts, 'paymentVersion' => $paymentVersion, 'postedTransfers' => $legs, 'pendingDeposits' => $pendingDeposits,
    ], JSON_THROW_ON_ERROR)."\n";
    exit;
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
// The isolated database is query-only for the entire observation. Require every base assignment's persisted
// event, settings identity and UTC window before displaying the joined assignment and customization amount.
$day = '2026-11-30';
$windows = new StoredDayWindowReader($context, new TenantSettingsHistory($db, $context), 20);
$depositCap = null;
try {
    $validWindows = $snapshot->run(function () use ($db, $binding, $profile, $day, $at, $windows): bool {
        $selected = $db->select('SELECT settings_history_id, window_from, window_to
            FROM public.statement_day_windows WHERE tenant_id = ? AND day = ? LIMIT 2', [$binding->value, $day], false);
        if (count($selected) !== 1) {
            return false;
        }
        $from = StoredInstant::parse($selected[0]->window_from);
        $to = StoredInstant::parse($selected[0]->window_to);
        if ($to > $at || !$windows->verifiesCapWindow($db, $binding, $day, (int) $selected[0]->settings_history_id, $from, $to, $from)) {
            return false;
        }
        $rows = $db->select('SELECT cap_day, cap_settings_history_id, cap_window_from, cap_window_to, cap_event_at
            FROM public.deposit_assignments WHERE tenant_id = ? AND agent_id = ? LIMIT 21', [$binding->value, $profile->agentId], false);
        if (count($rows) > 20) {
            return false;
        }
        foreach ($rows as $row) {
            $event = StoredInstant::parse($row->cap_event_at);
            if ($event > $at || !$windows->verifiesCapWindow($db, $binding, $row->cap_day, (int) $row->cap_settings_history_id,
                StoredInstant::parse($row->cap_window_from), StoredInstant::parse($row->cap_window_to), $event)) {
                return false;
            }
        }
        return true;
    });
    if ($validWindows) {
        $history = (new DepositCapHistoryReader($snapshot, new DepositDailyUsageReader($db, $context),
            new DepositReservationSource($context), $windows))->read($profile->agentId, $day, 20);
        $depositCap = ['day' => $history->capDay, 'currency' => 'ETB', 'retained' => $history->retainedAmount->toString(),
            'assignmentCount' => $history->assignmentCount];
    }
} catch (UnexpectedValueException|InvalidArgumentException|DomainException) {
    $depositCap = null;
}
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
    'paymentVersion' => $paymentVersion,
    'float' => $amounts,
    'tenantTransferPairs' => $pairs->name, 'pendingDeposits' => $pendingDeposits, 'withdrawalCancelFeature' => $cancelFeature, 'historicalDepositCap' => $depositCap,
    'providerJournal' => $journal?->value,
    'settings' => $settings === null ? null : ['currency' => $tenant->operatingCurrency, 'version' => $settings->version,
        'effectiveFrom' => $settings->effectiveFrom->setTimezone(new DateTimeZone('UTC'))->format('Y-m-d\TH:i:s.u\Z'),
        'timezone' => $settings->timezone->getName(), 'depositExpirySeconds' => $settings->depositExpirySeconds],
], JSON_THROW_ON_ERROR)."\n";
