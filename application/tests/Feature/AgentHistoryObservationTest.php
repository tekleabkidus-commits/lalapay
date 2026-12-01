<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Agents\Infrastructure\Repositories\TenantAgentStatusReader;
use App\Modules\Tenancy\Infrastructure\Repositories\AdoptedPaymentMethodReader;
use App\Modules\AgentPaymentAccounts\Domain\ValueObjects\AccountApprovalBasis;
use App\Modules\AgentPaymentAccounts\Domain\ValueObjects\PaymentAccountVersion;
use Closure;
use Illuminate\Database\Connection;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\AgentHierarchy\Infrastructure\Repositories\HistoricalLineageReader;
use App\Modules\AgentPaymentAccounts\Infrastructure\Repositories\PaymentAccountVersionReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use LengthException;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;
use UnexpectedValueException;

#[RequiresPhpExtension('pdo_sqlite')]
final class AgentHistoryObservationTest extends TestCase
{
    private PDO $pdo;
    private SQLiteConnection $db;
    private TenantContext $tenant;
    private HistoricalLineageReader $hierarchy;
    private PaymentAccountVersionReader $accounts;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agent_hierarchy_history(id INTEGER, tenant_id INTEGER, agent_id INTEGER, parent_agent_id INTEGER,
                effective_from TEXT, effective_to TEXT);
            INSERT INTO public.agent_hierarchy_history VALUES
                (7,1,4,2,'2026-01-01T00:00:00Z','2026-04-01T00:00:00.000010Z'),
                (8,1,4,3,'2026-04-01T03:00:00.000010+03:00',NULL),
                (9,1,2,NULL,'2026-01-01T00:00:00Z',NULL),
                (10,1,3,2,'2026-01-01T00:00:00Z',NULL),
                (11,2,4,NULL,'2026-01-01T00:00:00Z',NULL);
            CREATE TABLE public.agent_payment_accounts(id INTEGER, tenant_id INTEGER, agent_id INTEGER,
                payment_method_id INTEGER,status TEXT,current_version_id INTEGER);
            CREATE TABLE public.agent_payment_account_versions(id INTEGER,account_id INTEGER,version_no INTEGER);
            CREATE TABLE public.agent_payment_account_approvals(tenant_id INTEGER,account_id INTEGER,
                requested_version_id INTEGER,mode_applied TEXT,status TEXT,decided_by INTEGER,decided_at TEXT);
            INSERT INTO public.agent_payment_accounts VALUES (101,1,4,17,'ACTIVE',55),(102,2,4,17,'ACTIVE',56);
            INSERT INTO public.agent_payment_account_versions VALUES (53,101,1),(55,101,2),(56,102,1);
            INSERT INTO public.agent_payment_account_approvals VALUES
                (1,101,55,'ADMIN_APPROVAL_REQUIRED','APPROVED',7,'2026-04-01T00:00:00Z'),
                (2,102,56,'ADMIN_APPROVAL_REQUIRED','APPROVED',6,'2026-04-01T00:00:00Z');
            SQL);
        $this->tenant = new TenantContext();
        $this->tenant->bind(1);
        $this->db = new SQLiteConnection($this->pdo);
        $snapshot = new TenantReadSnapshot($this->db, $this->tenant);
        $this->hierarchy = new HistoricalLineageReader($snapshot);
        $this->accounts = new PaymentAccountVersionReader($snapshot);
    }

    private function agentAndMethod(): void
    {
        $this->pdo->exec(<<<'SQL'
            ALTER TABLE public.agent_payment_account_versions ADD COLUMN created_at TEXT;
            UPDATE public.agent_payment_account_versions SET created_at='2026-03-31T19:00:00-05:00';
            CREATE TABLE public.agents (id INTEGER,tenant_id INTEGER,status TEXT);
            CREATE TABLE public.tenant_payment_methods (id INTEGER,tenant_id INTEGER,catalog_id INTEGER,deposit_enabled INTEGER,withdrawal_enabled INTEGER,maintenance INTEGER);
            CREATE TABLE public.payment_methods_catalog (id INTEGER, code TEXT);
            INSERT INTO public.agents VALUES (4,1,'ACTIVE'),(4,2,'ACTIVE');
            INSERT INTO public.tenant_payment_methods VALUES (17,1,6,1,0,0),(17,2,6,1,0,0);
            INSERT INTO public.payment_methods_catalog VALUES (6,'BANK_TRANSFER');
            SQL);
    }

    private function accountWithBasis(Closure $authority, ?TenantId $binding = null): ?PaymentAccountVersion
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $clock = new class implements Clock {
            public function now(): DateTimeImmutable { return new DateTimeImmutable('2026-04-02T00:00:00Z'); }
        };
        return $this->accounts->depositAccount($binding ?? $this->tenant->current(),4,17,
            new TenantAgentStatusReader($this->db,$this->tenant), new AdoptedPaymentMethodReader($this->db,$this->tenant),
            $authority,$clock);
    }

    public function test_reported_account_binds_actual_agent_method_and_exact_historical_approval_authority(): void
    {
        $this->agentAndMethod();
        $manual = function (Connection $primary, PaymentAccountVersion $version, DateTimeImmutable $at, string $mode, ?int $decider) {
            self::assertSame($this->db,$primary);
            self::assertSame(1,$primary->transactionLevel());
            self::assertSame('ADMIN_APPROVAL_REQUIRED',$mode);
            self::assertSame(7,$decider);
            return AccountApprovalBasis::manual($version,$at,'AGENT',4,7,true,true);
        };
        $version = $this->accountWithBasis($manual);
        self::assertSame(55,$version?->versionId);
        self::assertNull($this->accountWithBasis(fn () => null));
        self::assertNull($this->accountWithBasis($manual,TenantId::fromInt(1)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::manual($v,$at,'TENANT_USER',7,7,true,true)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::manual($v,$at,'AGENT',5,7,true,true)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::manual($v,$at,'AGENT',4,7,false,true)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::manual($v,$at,'AGENT',4,7,true,false)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::manual($v,$at,'AGENT',4,8,true,true)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::manual($v,$at->modify('-1 microsecond'),'AGENT',4,7,true,true)));
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::automatic($v,$at,7,true)));
        $this->pdo->exec("PRAGMA query_only=OFF; UPDATE public.agent_payment_account_approvals SET mode_applied='AUTO_APPROVE',decided_by=NULL WHERE tenant_id=1");
        self::assertSame(55,$this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::automatic($v,$at,null,true))?->versionId);
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::automatic($v,$at,null,false)));
        $foreign = new PaymentAccountVersion(TenantId::fromInt(2), 4, 17, 101, 55, 2);
        self::assertNull($this->accountWithBasis(fn ($db,$v,$at) => AccountApprovalBasis::automatic($foreign,$at,null,true)));
    }

    private function coverage(int $budget, Closure $basis, ?TenantId $tenant = null): ?array
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $clock = new class implements Clock {
            public function now(): DateTimeImmutable { return new DateTimeImmutable('2026-04-02T00:00:00Z'); }
        };
        return $this->accounts->approvedDepositAccounts($tenant ?? $this->tenant->current(), 4, $budget,
            new TenantAgentStatusReader($this->db, $this->tenant), new AdoptedPaymentMethodReader($this->db, $this->tenant), $basis, $clock);
    }

    private function secondCandidate(): void
    {
        $this->pdo->exec(<<<'SQL'
            INSERT INTO public.tenant_payment_methods VALUES (23,1,8,1,0,0);
            INSERT INTO public.payment_methods_catalog VALUES (8,'SECOND');
            INSERT INTO public.agent_payment_accounts VALUES (103,1,4,23,'ACTIVE',59),(104,1,5,29,'ACTIVE',60);
            INSERT INTO public.agent_payment_account_versions VALUES (59,103,1,'2026-04-01T00:00:00Z');
            INSERT INTO public.agent_payment_account_approvals VALUES (1,103,59,'AUTO_APPROVE','APPROVED',NULL,'2026-04-01T00:05:00Z');
            SQL);
    }

    public function test_coverage_reads_each_scoped_active_candidate_against_its_approval_mode_and_method(): void
    {
        $this->agentAndMethod();
        $this->secondCandidate();
        $basis = function (Connection $db, PaymentAccountVersion $version, DateTimeImmutable $at, string $mode) {
            self::assertSame($this->db, $db);
            self::assertSame(1, $db->transactionLevel());
            return $mode === 'AUTO_APPROVE' ? AccountApprovalBasis::automatic($version, $at, null, true)
                : AccountApprovalBasis::manual($version, $at, 'AGENT', 4, 7, true, true);
        };
        self::assertSame([55,59], array_column($this->coverage(2, $basis), 'versionId'));
        self::assertNull($this->coverage(2, $basis, TenantId::fromInt(1)));
        $this->pdo->exec("PRAGMA query_only=OFF; UPDATE public.tenant_payment_methods SET maintenance=1 WHERE id=23");
        self::assertSame([55], array_column($this->coverage(2, $basis), 'versionId'));
        $this->pdo->exec("PRAGMA query_only=OFF; INSERT INTO public.agent_payment_accounts VALUES (105,1,4,17,'ACTIVE',NULL)");
        self::assertSame([], $this->coverage(2, $basis));
        $this->pdo->exec("PRAGMA query_only=OFF; UPDATE public.agents SET status='SUSPENDED' WHERE tenant_id=1");
        self::assertNull($this->coverage(2, $basis));
    }

    public function test_coverage_budget_rejects_partial_listing_before_any_approval_is_read(): void
    {
        $this->agentAndMethod();
        $this->secondCandidate();
        $this->expectException(LengthException::class);
        $this->coverage(1, static function () { self::fail('An over-budget observation consulted an approval.'); });
    }

    public static function excludedAccounts(): iterable
    {
        yield 'pending agent' => ["UPDATE public.agents SET status='PENDING' WHERE tenant_id=1"];
        yield 'blocked agent' => ["UPDATE public.agents SET status='BLOCKED' WHERE tenant_id=1"];
        yield 'foreign agent only' => ['DELETE FROM public.agents WHERE tenant_id=1'];
        yield 'disabled method' => ['UPDATE public.tenant_payment_methods SET deposit_enabled=0 WHERE tenant_id=1'];
        yield 'maintenance method' => ['UPDATE public.tenant_payment_methods SET maintenance=1 WHERE tenant_id=1'];
        yield 'foreign method only' => ['DELETE FROM public.tenant_payment_methods WHERE tenant_id=1'];
        yield 'method not in catalog' => ['DELETE FROM public.payment_methods_catalog'];
        yield 'after original decision by one microsecond' => ["UPDATE public.agent_payment_account_versions SET created_at='2026-04-01T00:00:00.000001Z'"];
        yield 'malformed creation offset' => ["UPDATE public.agent_payment_account_versions SET created_at='2026-04-01T00:00:00+19:00'"];
        yield 'future decision' => ["UPDATE public.agent_payment_account_approvals SET decided_at='2026-04-02T00:00:00.000001Z'"];
        yield 'invalid stored offset' => ["UPDATE public.agent_payment_account_approvals SET decided_at='2026-04-01T00:00:00+18:00'"];
        yield 'wrong version approval' => ['UPDATE public.agent_payment_account_approvals SET requested_version_id=53'];
    }

    #[DataProvider('excludedAccounts')]
    public function test_missing_ready_account_facts_stop_before_approval_lookup(string $change): void
    {
        $this->agentAndMethod();
        $this->pdo->exec($change);
        self::assertNull($this->accountWithBasis(static function () { self::fail('Ineligible account reached the approval owner.'); }));
    }

    public function test_historical_half_open_intervals_offset_equality_and_tenant_bound_root(): void
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $before = new DateTimeImmutable('2026-04-01T00:00:00.000009Z');
        $cutover = new DateTimeImmutable('2026-04-01T00:00:00.000010Z');
        self::assertSame([7,9], array_column($this->hierarchy->at(4, $before, 3), 'historyId'));
        self::assertSame([8,10,9], array_column($this->hierarchy->at(4, $cutover, 4), 'historyId'));
        self::assertSame([], $this->hierarchy->at(4, new DateTimeImmutable('2025-12-01Z'), 2));
        self::assertSame([], $this->hierarchy->at(44, $cutover, 2));
        $this->tenant->clear();
        $this->tenant->bind(2);
        self::assertSame([11], array_column($this->hierarchy->at(4, $cutover, 1), 'historyId'));
    }

    public function test_history_budget_covers_ancestors_and_closed_versions_without_partial_output(): void
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $this->expectException(LengthException::class);
        $this->hierarchy->at(4, new DateTimeImmutable('2026-05-11Z'), 3);
    }

    public static function invalidHistory(): iterable
    {
        yield 'gap' => ["UPDATE public.agent_hierarchy_history SET effective_to='2026-03-31T00:00:00Z' WHERE id=7"];
        yield 'overlap' => ["UPDATE public.agent_hierarchy_history SET effective_to='2026-04-02T00:00:00Z' WHERE id=7"];
        yield 'two open rows' => ["UPDATE public.agent_hierarchy_history SET effective_to=NULL WHERE id=7"];
        yield 'no open interval' => ["UPDATE public.agent_hierarchy_history SET effective_to='2026-09-01T00:00:00Z' WHERE id=8"];
        yield 'cycle' => ["UPDATE public.agent_hierarchy_history SET parent_agent_id=4 WHERE id=9"];
        yield 'self' => ["UPDATE public.agent_hierarchy_history SET parent_agent_id=4 WHERE id=8"];
        yield 'foreign ancestor' => ["UPDATE public.agent_hierarchy_history SET tenant_id=2 WHERE id=9"];
        yield 'invalid timestamp' => ["UPDATE public.agent_hierarchy_history SET effective_from='2026-02-30T00:00:00Z' WHERE id=8"];
        yield 'no timezone' => ["UPDATE public.agent_hierarchy_history SET effective_from='2026-01-01T00:00:00' WHERE id=8"];
        yield 'duplicate tenant history ID' => ["UPDATE public.agent_hierarchy_history SET id=8 WHERE id=9"];
    }

    #[DataProvider('invalidHistory')]
    public function test_incomplete_or_inconsistent_lineage_is_never_returned(string $sql): void
    {
        $this->pdo->exec($sql);
        $this->pdo->exec('PRAGMA query_only=ON');
        $this->expectException(UnexpectedValueException::class);
        $this->hierarchy->at(4, new DateTimeImmutable('2026-05-01Z'), 15);
    }

    public function test_meta_only_account_read_remains_scoped_without_loading_private_fields(): void
    {
        // Fixture deliberately has no holder, mask, encrypted data, search token or vault column.
        $this->pdo->exec('PRAGMA query_only=ON');
        $old = $this->accounts->manualActiveVersion(4, 17);
        self::assertNotNull($old);
        self::assertSame([1,4,17,101,55,2], [$old->tenant->value,$old->agentId,$old->methodId,$old->accountId,$old->versionId,$old->versionNumber]);
        self::assertNull($this->accounts->manualActiveVersion(3, 17));
        self::assertNull($this->accounts->manualActiveVersion(4, 18));
        $this->tenant->clear();
        $this->tenant->bind(2);
        self::assertSame(56, $this->accounts->manualActiveVersion(4, 17)?->versionId);
        self::assertSame(55, $old->versionId);
    }

    public static function unverifiedVersion(): iterable
    {
        yield 'not active' => ["UPDATE public.agent_payment_accounts SET status='INACTIVE' WHERE id=101"];
        yield 'removed' => ["UPDATE public.agent_payment_accounts SET status='REMOVED' WHERE id=101"];
        yield 'prior version approval' => ['UPDATE public.agent_payment_account_approvals SET requested_version_id=53 WHERE tenant_id=1'];
        yield 'foreign approver row' => ['UPDATE public.agent_payment_account_approvals SET tenant_id=2 WHERE account_id=101'];
        yield 'wrong owner pointer' => ['UPDATE public.agent_payment_accounts SET current_version_id=56 WHERE id=101'];
        yield 'pointer not newest' => ['INSERT INTO public.agent_payment_account_versions VALUES(59,101,3)'];
        yield 'pending' => ["UPDATE public.agent_payment_account_approvals SET status='PENDING' WHERE tenant_id=1"];
        yield 'rejected' => ["UPDATE public.agent_payment_account_approvals SET status='REJECTED' WHERE tenant_id=1"];
        yield 'auto mode' => ["UPDATE public.agent_payment_account_approvals SET mode_applied='AUTO_APPROVE' WHERE tenant_id=1"];
        yield 'missing decision' => ['UPDATE public.agent_payment_account_approvals SET decided_by=NULL WHERE tenant_id=1'];
        yield 'duplicate decisions' => ['INSERT INTO public.agent_payment_account_approvals SELECT * FROM public.agent_payment_account_approvals WHERE tenant_id=1'];
        yield 'ambiguous unscoped version owner' => ["INSERT INTO public.agent_payment_accounts VALUES(101,2,5,18,'INACTIVE',55)"];
        yield 'second active row without version' => ["INSERT INTO public.agent_payment_accounts VALUES(105,1,4,17,'ACTIVE',NULL)"];
    }

    #[DataProvider('unverifiedVersion')]
    public function test_ambiguous_or_unapproved_version_is_withheld(string $sql): void
    {
        $this->pdo->exec($sql);
        $this->pdo->exec('PRAGMA query_only=ON');
        self::assertNull($this->accounts->manualActiveVersion(4, 17));
    }
}
