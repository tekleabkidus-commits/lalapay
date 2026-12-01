<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalAction;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalBinding;
use App\Modules\Authorization\Infrastructure\Repositories\TenantApprovalSubjectReader;
use DateTimeImmutable;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\ActivationStaffCoverage;
use App\Modules\Tenancy\Domain\Rules\ActivationReadiness;
use App\Modules\Authorization\Domain\ValueObjects\TenantPermissionCeiling;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Infrastructure\Repositories\CurrentTenantStaffPermissions;
use App\Modules\Identity\Infrastructure\Repositories\CurrentTenantStaff;
use Closure;
use Illuminate\Database\Connection;
use Illuminate\Database\Events\QueryExecuted;
use Illuminate\Database\QueryException;
use Illuminate\Database\SQLiteConnection;
use Illuminate\Events\Dispatcher;
use LogicException;
use PDO;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

/** Minimal owner-column fixture for current read contracts. Production IAM schema and grants are unqualified. */
#[RequiresPhpExtension('pdo_sqlite')]
final class TenantStaffPermissionReadTest extends TestCase
{
    private string $file;
    private PDO $writer;
    private Connection $db;
    private TenantContext $context;
    private TenantId $tenant;

    protected function setUp(): void
    {
        $this->file = tempnam(sys_get_temp_dir(), 'iam-read-');
        $this->writer = new PDO('sqlite:' . $this->file);
        $this->writer->exec(<<<'SQL'
            PRAGMA journal_mode=WAL;
            CREATE TABLE tenant_users (id INTEGER PRIMARY KEY, tenant_id INTEGER, status TEXT, mfa_enrolled INTEGER);
            CREATE TABLE permissions (id INTEGER PRIMARY KEY, key TEXT UNIQUE, saas_only INTEGER);
            CREATE TABLE platform_grant_boundaries (permission_id INTEGER UNIQUE);
            CREATE TABLE roles (id INTEGER PRIMARY KEY, tenant_id INTEGER, active INTEGER, is_template INTEGER);
            CREATE TABLE user_roles (user_realm TEXT, user_id INTEGER, role_id INTEGER);
            CREATE TABLE role_permissions (role_id INTEGER, permission_id INTEGER);
            CREATE TABLE user_permission_overrides (user_realm TEXT, user_id INTEGER, permission_id INTEGER, effect TEXT);
            INSERT INTO tenant_users VALUES (1,7,'ACTIVE',1),(2,7,'ACTIVE',0),(3,8,'ACTIVE',1),(4,7,'LOCKED',1);
            INSERT INTO permissions VALUES (1,'float_transfers.correct',0),(2,'agents.view',0),(3,'settings.features.edit',1);
            INSERT INTO roles VALUES (10,7,1,0),(20,8,1,0),(30,7,0,0),(40,NULL,1,1);
            INSERT INTO role_permissions VALUES (10,1),(20,1),(30,1),(40,1);
            INSERT INTO platform_grant_boundaries VALUES (1),(2),(3);
            INSERT INTO user_roles VALUES ('TENANT',1,10),('TENANT',2,20),('TENANT',2,30),('TENANT',2,40),('AGENT',2,10);
            INSERT INTO user_permission_overrides VALUES ('TENANT',2,2,'ALLOW'),('SAAS',2,1,'ALLOW'),('TENANT',2,3,'ALLOW');
            SQL);
        $observer = new PDO('sqlite::memory:');
        $observer->prepare('ATTACH DATABASE ? AS public')->execute([$this->file]);
        $observer->exec('PRAGMA query_only=ON');
        $this->db = new SQLiteConnection($observer);
        $this->context = new TenantContext();
        $this->tenant = $this->context->bind(7);
    }

    protected function tearDown(): void
    {
        $this->context->clear();
        unset($this->db, $this->writer);
        foreach (['', '-wal', '-shm'] as $suffix) {
            if (is_file($this->file . $suffix)) {
                unlink($this->file . $suffix);
            }
        }
    }

    private function reader(?Closure $readCeiling): CurrentTenantStaffPermissions
    {
        return new CurrentTenantStaffPermissions($this->db, $this->context,
            (new CurrentTenantStaff($this->context))->activeMfaEnrollment(...), $readCeiling);
    }

    private function fixtureCeiling(): Closure
    {
        return static fn (Connection $db, TenantId $tenant): TenantPermissionCeiling =>
            new TenantPermissionCeiling($tenant, ['agents.view', 'float_transfers.correct', 'settings.features.edit']);
    }

    public function test_tenant_activation_coverage_counts_current_distinct_eligible_holders_for_each_core_action(): void
    {
        $keys = [...ActivationStaffCoverage::CORE_DUAL, 'emergency.activate'];
        $this->writer->exec("UPDATE tenant_users SET mfa_enrolled=1 WHERE id=2;
            INSERT INTO tenant_users VALUES (5,7,'ACTIVE',0);
            INSERT INTO user_roles VALUES ('TENANT',2,10),('TENANT',3,10),('TENANT',4,10)");
        $perm = $this->writer->prepare('INSERT INTO permissions VALUES (?,?,0)');
        foreach ($keys as $offset => $key) {
            $id = 10 + $offset;
            $perm->execute([$id, $key]);
            $this->writer->exec("INSERT INTO platform_grant_boundaries VALUES ($id)");
            if ($key === 'emergency.activate') {
                $this->writer->exec("INSERT INTO user_permission_overrides VALUES ('TENANT',5,$id,'ALLOW')");
            } else {
                $this->writer->exec("INSERT INTO role_permissions VALUES (10,$id)");
            }
        }
        $identity = new CurrentTenantStaff($this->context);
        $grants = $this->reader(fn () => new TenantPermissionCeiling($this->tenant, $keys));
        $coverage = $grants->activationCoverage($identity->enrollments(...), 3);
        self::assertNotNull($coverage);
        self::assertTrue($coverage->hasEmergencyActivator);
        foreach (ActivationStaffCoverage::CORE_DUAL as $key) {
            self::assertSame([1,2], $coverage->activeMfaHolders[$key]);
        }
        self::assertSame(['seed_verification'], ActivationReadiness::withObservedStaff($this->tenant,false,true,true,$coverage)->outstanding());
        $this->writer->exec("INSERT INTO user_permission_overrides VALUES ('TENANT',2,14,'DENY')");
        $changed = $grants->activationCoverage($identity->enrollments(...), 3);
        self::assertSame(['withdrawals.resolve_post_payout_exception'],
            ActivationReadiness::withObservedStaff($this->tenant,true,true,true,$changed)->outstanding());
        $this->writer->exec('UPDATE tenant_users SET mfa_enrolled=0 WHERE id=1; DELETE FROM platform_grant_boundaries WHERE permission_id=15');
        $changed = $grants->activationCoverage($identity->enrollments(...), 3);
        self::assertFalse($changed->hasEmergencyActivator);
        self::assertSame([2], $changed->activeMfaHolders['deposits.resolve_on_behalf_confirm']);
        self::assertSame([], $changed->activeMfaHolders['withdrawals.resolve_post_payout_exception']);
        self::assertNull($this->reader(null)->activationCoverage($identity->enrollments(...), 3));
        self::assertNull($this->reader(fn () => new TenantPermissionCeiling(TenantId::fromInt(7), $keys))->activationCoverage($identity->enrollments(...),3));
        $this->context->clear();
        $rebound = $this->context->bind(7);
        self::assertSame(['emergency.activate',...ActivationStaffCoverage::CORE_DUAL],
            ActivationReadiness::withObservedStaff($rebound,true,true,true,$coverage)->outstanding());
    }

    public function test_incomplete_active_identity_inventory_never_certifies_activation_coverage(): void
    {
        $grants = $this->reader($this->fixtureCeiling());
        $readIds = (new CurrentTenantStaff($this->context))->enrollments(...);
        $this->expectException(\LengthException::class);
        $grants->activationCoverage($readIds, 1);
    }

    public function test_approval_matches_subject_and_current_actor_prerequisites_on_one_snapshot(): void
    {
        $ref = 'ffffffff-0000-4000-8000-000000000001';
        $intent = new ApprovalBinding($this->tenant, 4, ApprovalAction::TransferCorrection, 'transfer', 6, hash('sha256','fixture'));
        $clock = new class implements Clock {
            public function now(): DateTimeImmutable { return new DateTimeImmutable('2026-12-01T10:00:00Z'); }
        };
        $this->writer->exec(<<<'SQL'
            CREATE TABLE dual_approval_requests (id INTEGER, public_ref TEXT, tenant_id INTEGER, action_type TEXT, resource_type TEXT,
                resource_id INTEGER, payload_hash TEXT, initiated_by INTEGER, approved_by INTEGER, status TEXT, created_at TEXT, decided_at TEXT, executed_at TEXT);
            INSERT INTO user_roles VALUES ('TENANT',2,10);
            UPDATE tenant_users SET mfa_enrolled=1 WHERE id=2;
            SQL);
        $this->writer->prepare("INSERT INTO dual_approval_requests VALUES (4,?,7,'TRANSFER_CORRECTION','transfer',6,?,1,2,'APPROVED',
            '2026-12-01T09:00:00Z','2026-12-01T09:30:00Z',NULL)")->execute([$ref, hash('sha256','fixture')]);
        $reader = new TenantApprovalSubjectReader($this->db, $this->context);
        $eligible = fn (Closure $deadline, ?Closure $ceiling, string $realm = 'TENANT'): bool =>
            $reader->matchesCurrentPrerequisites($ref, $intent, 1, $realm, 2, $this->reader($ceiling), $deadline, $clock);
        $future = static fn (): DateTimeImmutable => new DateTimeImmutable('2026-12-01T11:00:00Z');
        self::assertFalse($eligible($future, null));
        self::assertFalse($eligible($future, $this->fixtureCeiling(), 'SAAS'));
        self::assertFalse($eligible(static fn () => null, $this->fixtureCeiling()));
        self::assertFalse($eligible($clock->now(...), $this->fixtureCeiling()));
        $revokeAtRead = function (Connection $db, ApprovalBinding $bound) use ($intent, $future): DateTimeImmutable {
            self::assertSame($this->db, $db);
            self::assertSame(1, $db->transactionLevel());
            self::assertTrue($intent->matches($bound));
            $this->writer->exec("UPDATE tenant_users SET mfa_enrolled=0 WHERE id=1");
            return $future();
        };
        self::assertTrue($eligible($revokeAtRead, $this->fixtureCeiling()));
        self::assertFalse($eligible($future, $this->fixtureCeiling()));
        $this->writer->exec("UPDATE tenant_users SET mfa_enrolled=1 WHERE id=1;
            INSERT INTO user_permission_overrides VALUES ('TENANT',2,1,'DENY')");
        self::assertFalse($eligible($future, $this->fixtureCeiling()));
        $this->writer->exec("DELETE FROM user_permission_overrides; UPDATE dual_approval_requests SET status='EXECUTED'");
        self::assertFalse($eligible($future, $this->fixtureCeiling()));
    }

    public function test_one_snapshot_limits_active_tenant_staff_catalog_roles_overrides_and_ceiling(): void
    {
        $reader = $this->reader($this->fixtureCeiling());
        $facts = $reader->observe('TENANT', 1, 2, 3, 4);
        self::assertSame([1, 2], array_keys($facts));
        self::assertTrue($facts[1]->mfaEnrolled);
        self::assertFalse($facts[2]->mfaEnrolled);
        $correct = TenantStaffPermission::FloatTransferCorrect;
        self::assertTrue($facts[1]->holds($this->tenant, 1, $correct));
        self::assertFalse($facts[2]->holds($this->tenant, 2, $correct));
        self::assertTrue($facts[2]->holds($this->tenant, 2, TenantStaffPermission::AgentView));
        self::assertFalse($facts[2]->holds($this->tenant, 2, TenantStaffPermission::FeatureEdit));
        self::assertSame([], $reader->observe('AGENT', 2));
        self::assertSame([], $reader->observe('SAAS', 1));

        foreach ([null, fn () => new TenantPermissionCeiling(TenantId::fromInt(8), [$correct->value]),
            fn () => new TenantPermissionCeiling($this->tenant, [])] as $ceiling) {
            self::assertFalse($this->reader($ceiling)->observe('TENANT', 1)[1]->holds($this->tenant, 1, $correct));
        }
        $this->writer->exec("INSERT INTO user_permission_overrides VALUES ('TENANT',1,1,'DENY')");
        self::assertFalse($reader->observe('TENANT', 1)[1]->holds($this->tenant, 1, $correct));
        $this->writer->exec("UPDATE user_permission_overrides SET effect=NULL WHERE user_realm='TENANT' AND user_id=1");
        self::assertFalse($reader->observe('TENANT', 1)[1]->holds($this->tenant, 1, $correct));
        $this->writer->exec("UPDATE user_permission_overrides SET effect='ALLOW' WHERE user_realm='TENANT' AND user_id=1");
        $this->writer->exec("DELETE FROM platform_grant_boundaries WHERE permission_id=1");
        self::assertFalse($reader->observe('TENANT', 1)[1]->holds($this->tenant, 1, $correct));
        $this->writer->exec("UPDATE tenant_users SET status='DISABLED' WHERE id=1");
        self::assertSame([], $reader->observe('TENANT', 1));
    }

    public function test_an_observation_from_a_previous_binding_cannot_supply_a_grant_after_revocation(): void
    {
        $reader = $this->reader($this->fixtureCeiling());
        $permission = TenantStaffPermission::FloatTransferCorrect;
        $previous = $reader->observe('TENANT', 1)[1];
        self::assertTrue($previous->holds($this->tenant, 1, $permission));

        $this->context->clear();
        $this->writer->exec("DELETE FROM user_roles WHERE user_realm='TENANT' AND user_id=1");
        $rebound = $this->context->bind(7);

        self::assertFalse($reader->observe('TENANT', 1)[1]->holds($rebound, 1, $permission));
        self::assertFalse($previous->holds($rebound, 1, $permission));
    }

    public function test_a_concurrent_revocation_changes_the_next_snapshot_without_mixing_the_current_reads(): void
    {
        $events = new Dispatcher();
        $fired = false;
        $events->listen(QueryExecuted::class, function (QueryExecuted $event) use (&$fired): void {
            if (!$fired && str_contains($event->sql, 'public.tenant_users')) {
                $fired = true;
                $this->writer->exec("DELETE FROM user_roles WHERE user_realm='TENANT' AND user_id=1");
            }
        });
        $this->db->setEventDispatcher($events);
        $reader = $this->reader($this->fixtureCeiling());
        $key = TenantStaffPermission::FloatTransferCorrect;
        self::assertTrue($reader->observe('TENANT', 1)[1]->holds($this->tenant, 1, $key));
        self::assertTrue($fired);
        self::assertFalse($reader->observe('TENANT', 1)[1]->holds($this->tenant, 1, $key));
    }

    public function test_ending_and_rebinding_same_tenant_during_grant_read_discards_the_result(): void
    {
        $events = new Dispatcher();
        $events->listen(QueryExecuted::class, function (QueryExecuted $event): void {
            if (str_contains($event->sql, 'permissions')) {
                $this->context->clear();
                $this->context->bind(7);
            }
        });
        $this->db->setEventDispatcher($events);
        $this->expectException(LogicException::class);
        $this->reader($this->fixtureCeiling())->observe('TENANT', 1);
    }

    public function test_uncommitted_writable_or_dirty_read_contexts_cannot_produce_observations(): void
    {
        $reader = $this->reader($this->fixtureCeiling());
        $this->db->beginTransaction();
        try {
            $reader->observe('TENANT', 1);
            self::fail('Existing transaction accepted.');
        } catch (LogicException $error) {
            self::assertStringContainsString('fresh committed', $error->getMessage());
        } finally {
            $this->db->rollBack();
        }
        foreach (['PRAGMA read_uncommitted=ON', 'PRAGMA read_uncommitted=OFF; PRAGMA query_only=OFF'] as $configuration) {
            $this->db->getPdo()->exec($configuration);
            try {
                $reader->observe('TENANT', 1);
                self::fail('Unsafe observation accepted.');
            } catch (LogicException $error) {
                self::assertStringContainsString('consistent snapshot', $error->getMessage());
            }
        }
    }

    public function test_observation_connection_rejects_a_writing_owner_callback(): void
    {
        $reader = $this->reader(static function (Connection $db, TenantId $binding): TenantPermissionCeiling {
            $db->update('UPDATE public.roles SET active=0');
            return new TenantPermissionCeiling($binding, []);
        });
        try {
            $reader->observe('TENANT', 1);
            self::fail('Writable callback accepted.');
        } catch (QueryException $error) {
            self::assertStringContainsString('readonly', $error->getMessage());
        }
        self::assertSame(1, $this->writer->query('SELECT active FROM roles WHERE id=10')->fetchColumn());
    }
}
