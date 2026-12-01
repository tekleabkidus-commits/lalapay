<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Domain\ValueObjects\TenantPermissionCeiling;
use App\Modules\Authorization\Infrastructure\Repositories\CurrentTenantStaffPermissions;
use App\Modules\Identity\Infrastructure\Repositories\CurrentTenantStaff;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Support\Backoffice\TenantBackofficeExercise;

final class TenantBackofficeQualificationTest extends TestCase
{
    private PDO $runtime;
    private PDO $audit;
    private PDO $observer;
    private string $auditFile;
    private TenantContext $context;
    private TenantBackofficeExercise $surface;
    private string $credentialA;
    private string $credentialB;
    private DateTimeImmutable $now;

    protected function setUp(): void
    {
        $this->runtime = new PDO('sqlite::memory:');
        $this->runtime->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE fixture_server_sessions(proof_digest TEXT,tenant_id INTEGER,user_id INTEGER,realm TEXT,session_ref TEXT,
                created_at TEXT,last_seen_at TEXT,absolute_expires_at TEXT,idle_expires_at TEXT,revoked_at TEXT);
            CREATE TABLE fixture_ceiling(tenant_id INTEGER,permission_key TEXT);
            CREATE TABLE public.tenant_users(id INTEGER PRIMARY KEY,tenant_id INTEGER,status TEXT,mfa_enrolled INTEGER);
            CREATE TABLE public.user_sessions(user_id INTEGER,user_realm TEXT,session_ref TEXT,revoked_at TEXT);
            CREATE TABLE public.permissions(id INTEGER PRIMARY KEY,key TEXT UNIQUE,saas_only INTEGER);
            CREATE TABLE public.roles(id INTEGER PRIMARY KEY,tenant_id INTEGER,active INTEGER,is_template INTEGER);
            CREATE TABLE public.role_permissions(role_id INTEGER,permission_id INTEGER);
            CREATE TABLE public.user_roles(user_id INTEGER,user_realm TEXT,role_id INTEGER);
            CREATE TABLE public.platform_grant_boundaries(permission_id INTEGER PRIMARY KEY);
            CREATE TABLE public.user_permission_overrides(user_id INTEGER,user_realm TEXT,permission_id INTEGER,effect TEXT);
            CREATE TABLE public.agents(id INTEGER,tenant_id INTEGER,public_ref TEXT,status TEXT,private_contact TEXT);
            INSERT INTO public.tenant_users VALUES (501,31,'ACTIVE',1),(502,32,'ACTIVE',1);
            INSERT INTO public.permissions VALUES(1,'agents.view',0);
            INSERT INTO public.roles VALUES(301,31,1,0),(302,32,1,0);
            INSERT INTO public.role_permissions VALUES(301,1),(302,1);
            INSERT INTO public.user_roles VALUES(501,'TENANT',301),(502,'TENANT',302);
            INSERT INTO public.platform_grant_boundaries VALUES(1);
            INSERT INTO fixture_ceiling VALUES(31,'agents.view'),(32,'agents.view');
            INSERT INTO public.agents VALUES(71,31,'tenant-a-agent','ACTIVE','sentinel-sensitive-A'),
                (72,32,'tenant-b-agent','SUSPENDED','sentinel-sensitive-B');
            SQL);
        $this->credentialA = bin2hex(random_bytes(32));
        $this->credentialB = bin2hex(random_bytes(32));
        foreach ([[31,501,$this->credentialA], [32,502,$this->credentialB]] as [$tenant, $actor, $credential]) {
            $ref = hash('sha256','fixture-session-'.$actor);
            $this->runtime->prepare("INSERT INTO fixture_server_sessions VALUES(?,?,?,'TENANT',?,
                '2026-12-01T08:00:00Z','2026-12-01T09:59:00Z','2026-12-01T16:00:00Z','2026-12-01T10:14:00Z',NULL)")
                ->execute([hash('sha256',$credential),$tenant,$actor,$ref]);
            $this->runtime->prepare("INSERT INTO public.user_sessions VALUES(?,'TENANT',?,NULL)")->execute([$actor,$ref]);
        }
        $this->runtime->exec('PRAGMA query_only=ON');
        $this->auditFile = tempnam(sys_get_temp_dir(), 'backoffice-audit-');
        $this->audit = new PDO('sqlite:'.$this->auditFile);
        $this->observer = new PDO('sqlite:'.$this->auditFile);
        $this->observer->exec('PRAGMA query_only=ON');
        $this->audit->exec('CREATE TABLE qualification_trace(tenant_id INTEGER,actor_id INTEGER,realm TEXT,action TEXT,outcome TEXT)');
        $this->context = new TenantContext();
        $db = new SQLiteConnection($this->runtime);
        $permissions = new CurrentTenantStaffPermissions($db,$this->context,(new CurrentTenantStaff($this->context))->activeMfaEnrollment(...),
            static function (Connection $primary, TenantId $tenant): ?TenantPermissionCeiling {
                $keys = $primary->table('fixture_ceiling')->where('tenant_id',$tenant->value)->useWritePdo()->pluck('permission_key')->all();
                return $keys === [] ? null : new TenantPermissionCeiling($tenant,$keys);
            });
        $this->surface = new TenantBackofficeExercise($db,$this->audit,$this->context,$permissions);
        $this->now = new DateTimeImmutable('2026-12-01T10:00:00Z');
    }

    protected function tearDown(): void
    {
        unset($this->surface, $this->observer, $this->audit);
        if (isset($this->auditFile) && is_file($this->auditFile)) {
            unlink($this->auditFile);
        }
    }

    private function change(string $sql): void
    {
        $this->runtime->exec('PRAGMA query_only=OFF');
        $this->runtime->exec($sql);
        $this->runtime->exec('PRAGMA query_only=ON');
    }

    public function test_connection_reuse_authorization_and_audit_are_bound_to_the_presented_fixture_identity(): void
    {
        $surface = $this->surface;
        self::assertSame(['public_ref'=>'tenant-a-agent','status'=>'ACTIVE'],$surface->read($this->credentialA,31,71,$this->now));
        self::assertNull($this->context->currentOrNull());
        self::assertNull($surface->read($this->credentialA,32,72,$this->now));
        self::assertNull($surface->read($this->credentialA,31,72,$this->now));
        self::assertSame(['public_ref'=>'tenant-b-agent','status'=>'SUSPENDED'],$surface->read($this->credentialB,32,72,$this->now));
        self::assertNull($surface->read('unknown-local-proof',31,71,$this->now));
        self::assertNull($this->context->currentOrNull());
        self::assertFalse($this->runtime->inTransaction());
        $events = $this->observer->query('SELECT tenant_id,actor_id,realm,action,outcome FROM qualification_trace ORDER BY rowid')->fetchAll(PDO::FETCH_NUM);
        self::assertSame([
            [31,501,'TENANT','agents.view','ALLOWED'],[31,501,'TENANT','agents.view','DENIED'],[31,501,'TENANT','agents.view','DENIED'],
            [32,502,'TENANT','agents.view','ALLOWED'],[null,null,null,'agents.view','DENIED'],
        ],$events);
        self::assertStringNotContainsString($this->credentialA,json_encode($events,JSON_THROW_ON_ERROR));
        self::assertStringNotContainsString('sentinel-sensitive',json_encode($events,JSON_THROW_ON_ERROR));
    }

    public static function lostAuthority(): iterable
    {
        yield 'tenant ceiling absent' => ['DELETE FROM fixture_ceiling WHERE tenant_id=31'];
        yield 'explicit deny' => ["INSERT INTO public.user_permission_overrides VALUES(501,'TENANT',1,'DENY')"];
        yield 'role revoked' => ['DELETE FROM public.user_roles WHERE user_id=501'];
        yield 'grant retired globally' => ['DELETE FROM public.platform_grant_boundaries'];
        yield 'actor locked' => ["UPDATE public.tenant_users SET status='LOCKED' WHERE id=501"];
        yield 'revoked session projection' => ["UPDATE public.user_sessions SET revoked_at='2026-12-01T10:00:00Z' WHERE user_id=501"];
        yield 'missing session projection' => ['DELETE FROM public.user_sessions WHERE user_id=501'];
        yield 'revoked server store' => ["UPDATE fixture_server_sessions SET revoked_at='2026-12-01T09:59:30Z' WHERE user_id=501"];
        yield 'absolute expiry equality' => ["UPDATE fixture_server_sessions SET absolute_expires_at='2026-12-01T10:00:00Z' WHERE user_id=501"];
        yield 'idle expiry equality' => ["UPDATE fixture_server_sessions SET idle_expires_at='2026-12-01T10:00:00Z' WHERE user_id=501"];
        yield 'future activity' => ["UPDATE fixture_server_sessions SET last_seen_at='2026-12-01T10:01:00Z' WHERE user_id=501"];
        yield 'nonstaff credential' => ["UPDATE fixture_server_sessions SET realm='AGENT' WHERE user_id=501"];
        yield 'ambiguous credential owner' => ['INSERT INTO fixture_server_sessions SELECT * FROM fixture_server_sessions WHERE user_id=501'];
    }

    #[DataProvider('lostAuthority')]
    public function test_next_read_reflects_permission_or_session_loss(string $mutation): void
    {
        self::assertNotNull($this->surface->read($this->credentialA,31,71,$this->now));
        $this->change($mutation);
        self::assertNull($this->surface->read($this->credentialA,31,71,$this->now));
        self::assertNull($this->context->currentOrNull());
        self::assertFalse($this->runtime->inTransaction());
    }

    public function test_preexisting_observer_transaction_cannot_produce_a_rollbackable_positive_receipt(): void
    {
        $this->audit->beginTransaction();
        try {
            $this->surface->read($this->credentialA,31,71,$this->now);
            self::fail('Borrowed audit transaction returned a protected observation.');
        } catch (\RuntimeException) {
            self::assertTrue($this->audit->inTransaction());
            self::assertSame(0,(int) $this->observer->query('SELECT count(*) FROM qualification_trace')->fetchColumn());
            self::assertNull($this->context->currentOrNull());
        } finally {
            $this->audit->rollBack();
        }
        self::assertNotNull($this->surface->read($this->credentialA,31,71,$this->now));
        self::assertSame(1,(int) $this->observer->query('SELECT count(*) FROM qualification_trace')->fetchColumn());
    }

    public function test_audit_error_discards_result_and_returns_a_clean_connection(): void
    {
        $this->audit->exec('DROP TABLE qualification_trace');
        try {
            $this->surface->read($this->credentialA,31,71,$this->now);
            self::fail('Unavailable audit returned a protected observation.');
        } catch (\PDOException) {
            self::assertNull($this->context->currentOrNull());
            self::assertFalse($this->runtime->inTransaction());
        }
    }
}
