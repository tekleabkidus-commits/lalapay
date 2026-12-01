<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalAction;
use App\Modules\Authorization\Domain\ValueObjects\PermissionCatalogInventory;
use App\Modules\Authorization\Infrastructure\Repositories\RealmCatalogReader;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalBinding;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffRoleTemplate;
use App\Modules\Authorization\Infrastructure\Repositories\FixedStaffCatalogReader;
use App\Modules\Authorization\Infrastructure\Repositories\TenantApprovalSubjectReader;
use App\Modules\Authorization\Infrastructure\Repositories\StaffTemplateGrantReader;
use App\Modules\Identity\Domain\ValueObjects\SessionBinding;
use App\Modules\Identity\Domain\ValueObjects\SessionObservation;
use App\Modules\Identity\Domain\ValueObjects\StepUpReplayIntent;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use App\Modules\Identity\Infrastructure\Repositories\TenantStepUpRetryReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use LogicException;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class OfflineAuthorizationEvidenceTest extends TestCase
{
    private PDO $pdo;
    private SQLiteConnection $db;
    private TenantContext $context;
    private TenantId $tenant;
    private Clock $clock;
    private const REF = 'aaaaaaaa-bbbb-4ccc-8ddd-eeeeeeeeeeee';

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.permissions (key TEXT, saas_only INTEGER, dangerous INTEGER, id INTEGER PRIMARY KEY);
            CREATE TABLE public.roles (id INTEGER, name TEXT, tenant_id INTEGER, is_template INTEGER, active INTEGER, cloned_from_role_id INTEGER);
            CREATE TABLE public.role_permissions (role_id INTEGER, permission_id INTEGER);
            CREATE TABLE public.tenant_users (id INTEGER, tenant_id INTEGER, status TEXT, mfa_enrolled INTEGER);
            CREATE TABLE public.user_sessions (user_id INTEGER, user_realm TEXT, session_ref TEXT COLLATE NOCASE, revoked_at TEXT);
            CREATE TABLE public.mfa_reauth_events (id INTEGER, user_id INTEGER, user_realm TEXT, session_ref TEXT,
                                                 action_type TEXT, succeeded INTEGER, created_at TEXT);
            CREATE TABLE public.dual_approval_requests (id INTEGER, public_ref TEXT, tenant_id INTEGER, action_type TEXT,
                resource_type TEXT, resource_id INTEGER, payload_hash TEXT, initiated_by INTEGER, approved_by INTEGER,
                status TEXT, created_at TEXT, decided_at TEXT, executed_at TEXT);
            INSERT INTO public.tenant_users VALUES (2,7,'ACTIVE',1);
            INSERT INTO public.user_sessions VALUES (2,'TENANT','fixture-session',NULL);
            INSERT INTO public.mfa_reauth_events VALUES (9,2,'TENANT','fixture-session','TRANSFER_CORRECTION',1,'2026-12-01 10:00:00+00');
            SQL);
        $this->pdo->prepare(<<<'SQL'
            INSERT INTO public.dual_approval_requests VALUES (4,?,7,'TRANSFER_CORRECTION','transfer',6,?,1,2,
                'APPROVED','2026-12-01T09:00:00Z','2026-12-01T09:59:59Z',NULL)
            SQL)->execute([self::REF, hash('sha256', 'fixture')]);
        $this->db = new SQLiteConnection($this->pdo);
        $this->context = new TenantContext();
        $this->tenant = $this->context->bind(7);
        $this->clock = new class implements Clock {
            public function now(): DateTimeImmutable { return new DateTimeImmutable('2026-12-01T10:04:59.999999Z'); }
        };
        $this->pdo->exec('PRAGMA query_only=ON');
    }

    private function change(string $sql): void
    {
        $this->pdo->exec('PRAGMA query_only=OFF');
        $this->pdo->exec($sql);
        $this->pdo->exec('PRAGMA query_only=ON');
    }

    public function test_qualified_generated_and_realm_metadata_come_from_actual_permission_rows(): void
    {
        $inventory = new PermissionCatalogInventory($this->tenant, ['fixture'=>['financial']], ['cases']);
        $reader = new RealmCatalogReader($this->db, $this->context);
        $expected = $inventory->generatedDanger + PermissionCatalogInventory::SAAS + PermissionCatalogInventory::AGENT;
        self::assertSame(array_keys($expected), $reader->inspect($inventory)['missing']);
        $this->pdo->exec('PRAGMA query_only=OFF');
        $add = $this->pdo->prepare('INSERT INTO public.permissions (key,saas_only,dangerous) VALUES (?,?,?)');
        foreach ($expected as $key => $dangerous) {
            $add->execute([$key, (int) array_key_exists($key, PermissionCatalogInventory::SAAS), (int) $dangerous]);
        }
        $this->pdo->exec('PRAGMA query_only=ON');
        self::assertSame(['missing'=>[], 'invalid'=>[]], $reader->inspect($inventory));
        $this->change("UPDATE public.permissions SET saas_only=0 WHERE key='saas.impersonate';
            UPDATE public.permissions SET dangerous=0 WHERE key='reports.fixture.export';
            UPDATE public.permissions SET dangerous=2 WHERE key='funding_requests.create';
            DELETE FROM public.permissions WHERE key='fraud.cases.view';
            INSERT INTO public.permissions (key,saas_only,dangerous) VALUES ('manual_deposits.create',0,1)");
        $result = $reader->inspect($inventory);
        self::assertSame(['fraud.cases.view'], $result['missing']);
        self::assertEqualsCanonicalizing(['saas.impersonate','reports.fixture.export','funding_requests.create','manual_deposits.create'], $result['invalid']);
        $this->expectException(LogicException::class);
        $reader->inspect(new PermissionCatalogInventory(TenantId::fromInt($this->tenant->value), [], []));
    }

    public function test_generated_matrix_uses_only_supplied_classifications_and_named_overrides(): void
    {
        $inventory = new PermissionCatalogInventory($this->tenant, [
            'fees'=>['financial'], 'quality'=>['performance','risk'], 'tickets'=>['operations'],
            'other'=>[], 'float_control'=>['financial'],
        ], ['cases','rules']);
        $viewers = [
            'fees'=>'OWN ADM FIN RPT RO', 'quality'=>'OWN ADM AGM RSK RPT RO', 'tickets'=>'OWN ADM SUP RPT RO',
            'other'=>'OWN ADM RPT RO', 'float_control'=>'OWN FIN RSK RPT',
        ];
        foreach (TenantStaffRoleTemplate::cases() as $role) {
            $expected = $inventory->expectedStaffGrants($role);
            foreach ($viewers as $id => $view) {
                self::assertSame(in_array($role->value, explode(' ', $view), true), in_array("reports.{$id}.view", $expected, true));
                $export = in_array($role->value, ['OWN','RPT'], true) || ($role->value === 'FIN' && in_array($id, ['fees','float_control'], true));
                self::assertSame($export, in_array("reports.{$id}.export", $expected, true));
            }
            self::assertSame(in_array($role->value, ['OWN','AGM','RSK','SUP','RPT'], true), in_array('fraud.cases.view', $expected, true));
        }
        $role = TenantStaffRoleTemplate::ReadOnly;
        $this->change("INSERT INTO public.roles VALUES (1,'Read Only',NULL,1,1,NULL);
            INSERT INTO public.permissions (id,key,saas_only,dangerous) VALUES (1,'reports.fees.view',0,0),(2,'manual_deposits.create',0,1);
            INSERT INTO public.role_permissions VALUES (1,1),(1,2)");
        $actual = (new StaffTemplateGrantReader($this->db, $this->context))->inspectInventory($role, $inventory);
        self::assertNotNull($actual);
        self::assertContains('reports.other.view', $actual['missing']);
        self::assertNotContains('reports.fees.view', $actual['missing']);
        self::assertSame(['manual_deposits.create'], $actual['unexpected']);
        $this->expectException(\InvalidArgumentException::class);
        new PermissionCatalogInventory($this->tenant, ['*'=>[]], []);
    }

    public function test_fixed_catalog_reports_exact_absent_invalid_and_forbidden_names(): void
    {
        $reader = new FixedStaffCatalogReader($this->db, $this->context);
        self::assertCount(155, $reader->inspect()['missing']);
        $this->pdo->exec('PRAGMA query_only=OFF');
        $add = $this->pdo->prepare('INSERT INTO public.permissions (key,saas_only,dangerous) VALUES (?,0,?)');
        foreach ([...TenantStaffRoleTemplate::allocatedKeys(), 'settings.notifications.edit'] as $key) {
            $add->execute([$key, (int) (TenantStaffPermission::tryFrom($key)?->dangerousClass() ?? false)]);
        }
        $this->pdo->exec('PRAGMA query_only=ON');
        self::assertSame(['missing'=>[], 'invalid'=>[], 'shorthand'=>[]], $reader->inspect());
        $this->change("DELETE FROM public.permissions WHERE key='agents.view';
            INSERT INTO public.permissions (key,saas_only,dangerous) VALUES ('routing.configure',0,1),('routing.view',0,0);
            UPDATE public.permissions SET dangerous=0 WHERE key='float_transfers.correct';
            UPDATE public.permissions SET saas_only=1 WHERE key='roles.manage'");
        $result = $reader->inspect();
        self::assertSame(['agents.view'], $result['missing']);
        self::assertEqualsCanonicalizing(['routing.view','roles.manage','float_transfers.correct'], $result['invalid']);
        self::assertSame(['routing.configure'], $result['shorthand']);
    }

    public function test_stored_global_templates_are_compared_before_local_boundary_intersection(): void
    {
        $reader = new StaffTemplateGrantReader($this->db, $this->context);
        self::assertNull($reader->inspect(TenantStaffRoleTemplate::ReadOnly));
        $this->pdo->exec('PRAGMA query_only=OFF');
        $permission = $this->pdo->prepare('INSERT INTO public.permissions (key,saas_only,dangerous) VALUES (?,0,0)');
        $role = $this->pdo->prepare('INSERT INTO public.roles VALUES (?,?,NULL,1,1,NULL)');
        $grant = $this->pdo->prepare('INSERT INTO public.role_permissions SELECT ?,id FROM public.permissions WHERE key=?');
        foreach (TenantStaffRoleTemplate::allocatedKeys() as $key) {
            $permission->execute([$key]);
        }
        foreach (TenantStaffRoleTemplate::cases() as $i => $template) {
            $role->execute([$i + 1, $template->sourceName()]);
            foreach ($template->fixedDefaults() as $key) {
                $grant->execute([$i + 1, $key]);
            }
        }
        $this->change("INSERT INTO public.roles VALUES (999,'Read Only',99,0,1,8)");
        foreach (TenantStaffRoleTemplate::cases() as $template) {
            self::assertSame(['missing'=>[], 'unexpectedFixed'=>[], 'outsideFixedCatalog'=>0], $reader->inspect($template));
        }
        $this->change("DELETE FROM public.role_permissions WHERE role_id=8 AND permission_id=(SELECT id FROM public.permissions WHERE key='agents.view');
            INSERT INTO public.role_permissions SELECT 8,id FROM public.permissions WHERE key='ledger.adjust';
            INSERT INTO public.permissions (key,saas_only,dangerous) VALUES ('reports.fixture.view',0,0);
            INSERT INTO public.role_permissions SELECT 8,id FROM public.permissions WHERE key='reports.fixture.view'");
        self::assertSame(['missing'=>['agents.view'], 'unexpectedFixed'=>['ledger.adjust'], 'outsideFixedCatalog'=>1],
            $reader->inspect(TenantStaffRoleTemplate::ReadOnly));
        $this->expectException(\UnexpectedValueException::class);
        $reader->inspect(TenantStaffRoleTemplate::ReadOnly, 1);
    }

    private function session(): SessionObservation
    {
        return new SessionObservation(new SessionBinding(UserRealm::Tenant, $this->tenant, 2, 'fixture-session'),
            new DateTimeImmutable('2026-12-01T09:00Z'), new DateTimeImmutable('2026-12-01T10:01Z'),
            new DateTimeImmutable('2026-12-02T00:00Z'), new DateTimeImmutable('2026-12-01T11:00Z'), null);
    }

    public static function invalidStepUpEvidence(): iterable
    {
        yield ['UPDATE public.user_sessions SET revoked_at=current_timestamp'];
        yield ["UPDATE public.user_sessions SET session_ref='FIXTURE-SESSION'"];
        yield ["UPDATE public.user_sessions SET user_realm='SAAS'"];
        yield ['INSERT INTO public.user_sessions SELECT * FROM public.user_sessions'];
        yield ['UPDATE public.tenant_users SET tenant_id=8'];
        yield ["UPDATE public.tenant_users SET status='LOCKED'"];
        yield ['UPDATE public.tenant_users SET mfa_enrolled=0'];
        yield ["UPDATE public.mfa_reauth_events SET session_ref='other'"];
        yield ["UPDATE public.mfa_reauth_events SET action_type='OTHER'"];
        yield ['UPDATE public.mfa_reauth_events SET user_id=3'];
        yield ['UPDATE public.mfa_reauth_events SET succeeded=0'];
        yield ["UPDATE public.mfa_reauth_events SET created_at='yesterday'"];
        yield ["UPDATE public.mfa_reauth_events SET created_at='2026-12-02T09:00:00+23'"];
        yield ["UPDATE public.mfa_reauth_events SET created_at='2026-11-31T10:00:00Z'"];
        yield ["UPDATE public.mfa_reauth_events SET created_at='2026-12-01T09:59:59.999999Z'"];
        yield ["UPDATE public.mfa_reauth_events SET created_at='2026-12-01T10:05:00Z'"];
        yield ['INSERT INTO public.mfa_reauth_events SELECT * FROM public.mfa_reauth_events'];
    }

    #[DataProvider('invalidStepUpEvidence')]
    public function test_retry_requires_current_session_and_exact_successful_event(string $mutation): void
    {
        $session = $this->session();
        $intent = new StepUpReplayIntent($session->binding, 'TRANSFER_CORRECTION', 'fixture-key', hash('sha256', 'fixture'));
        $changed = new StepUpReplayIntent($session->binding, 'TRANSFER_CORRECTION', 'fixture-key', hash('sha256', 'altered'));
        $reader = new TenantStepUpRetryReader($this->db, $this->context);
        self::assertTrue($reader->matchesRecordedRetry($session, $intent, $intent, 9, 300, $this->clock));
        self::assertFalse($reader->matchesRecordedRetry($session, $intent, $changed, 9, 300, $this->clock));
        self::assertFalse($reader->matchesRecordedRetry(null, $intent, $intent, 9, 300, $this->clock));
        $this->change($mutation);
        self::assertFalse($reader->matchesRecordedRetry($session, $intent, $intent, 9, 300, $this->clock));
    }

    public static function invalidApprovals(): iterable
    {
        foreach (["status='PENDING'", "status='EXECUTED'", "executed_at='2026-12-01T10:00Z'", 'initiated_by=2',
            'approved_by=3', 'tenant_id=8', 'id=99', 'resource_id=5', "resource_type='case'", "action_type='DEBT_WRITE_OFF'",
            "payload_hash='bad'", "decided_at='tomorrow'", "decided_at='2026-12-01T08:00:00Z'",
            "created_at='2026-12-50T09:00:00Z'", "decided_at='2026-12-02T00:00:00Z'"] as $field) {
            yield $field => ['UPDATE public.dual_approval_requests SET '.$field];
        }
        yield 'duplicate' => ['INSERT INTO public.dual_approval_requests SELECT * FROM public.dual_approval_requests'];
    }

    #[DataProvider('invalidApprovals')]
    public function test_approval_is_bound_to_tenant_public_reference_subject_actors_and_payload(string $mutation): void
    {
        $intent = new ApprovalBinding($this->tenant, 4, ApprovalAction::TransferCorrection, 'transfer', 6, hash('sha256', 'fixture'));
        $reader = new TenantApprovalSubjectReader($this->db, $this->context);
        self::assertTrue($reader->matchesRecordedApproval(strtoupper(self::REF), $intent, 1, 2, $this->clock));
        self::assertFalse($reader->matchesRecordedApproval(self::REF, $intent, 2, 2, $this->clock));
        $changed = new ApprovalBinding($this->tenant, 4, ApprovalAction::TransferCorrection, 'transfer', 6, hash('sha256', 'changed'));
        self::assertFalse($reader->matchesRecordedApproval(self::REF, $changed, 1, 2, $this->clock));
        $this->change($mutation);
        self::assertFalse($reader->matchesRecordedApproval(self::REF, $intent, 1, 2, $this->clock));
        $this->context->clear();
        $this->context->bind(7);
        $this->expectException(LogicException::class);
        $reader->matchesRecordedApproval(self::REF, $intent, 1, 2, $this->clock);
    }
}
