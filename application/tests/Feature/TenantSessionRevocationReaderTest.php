<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Identity\Domain\ValueObjects\SessionBinding;
use App\Modules\Identity\Domain\ValueObjects\SessionObservation;
use App\Modules\Identity\Domain\ValueObjects\SessionRevocationState;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use App\Modules\Identity\Infrastructure\Repositories\TenantSessionRevocationReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use LogicException;
use PDO;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class TenantSessionRevocationReaderTest extends TestCase
{
    private PDO $pdo;
    private SQLiteConnection $connection;
    private TenantContext $context;
    private TenantId $tenant;
    private TenantSessionRevocationReader $reader;
    private string $reference;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.tenant_users (id INTEGER PRIMARY KEY, tenant_id INTEGER);
            CREATE TABLE public.user_sessions (user_realm TEXT, user_id INTEGER, session_ref TEXT COLLATE NOCASE,
                                               last_seen_at TEXT, revoked_at TEXT);
            INSERT INTO public.tenant_users VALUES (41,7), (42,8), (43,7);
            SQL);
        // A fixture digest stands in for the opaque store-provided reference.
        $this->reference = hash('sha256', 'synthetic projection record');
        $insert = $this->pdo->prepare('INSERT INTO public.user_sessions VALUES (?, ?, ?, ?, ?)');
        foreach ([['TENANT',41,null], ['TENANT',42,'2026-01-15T00:00:00Z'],
            ['AGENT',41,'2026-02-12T00:00:00Z'], ['SAAS',41,'2026-02-13T00:00:00Z']] as [$realm,$id,$revocation]) {
            $insert->execute([$realm,$id,$this->reference,'2026-01-01T00:00:00Z',$revocation]);
        }
        $this->pdo->exec('PRAGMA query_only=ON');
        $this->connection = new SQLiteConnection($this->pdo);
        $this->context = new TenantContext();
        $this->tenant = $this->context->bind(7);
        $this->reader = new TenantSessionRevocationReader($this->connection, $this->context);
    }

    private function session(int $user = 41): SessionBinding
    {
        return new SessionBinding(UserRealm::Tenant, $this->tenant, $user, $this->reference);
    }

    public function test_only_the_matching_tenant_principal_realm_and_reference_can_supply_a_marker(): void
    {
        $expected = $this->session();
        self::assertSame(SessionRevocationState::NoRecordedRevocation, $this->reader->inspect($expected));
        self::assertSame(SessionRevocationState::Missing, $this->reader->inspect($this->session(42)));
        self::assertSame(SessionRevocationState::Missing, $this->reader->inspect($this->session(43)));
        $this->pdo->exec("PRAGMA query_only=OFF; UPDATE public.user_sessions SET revoked_at='2026-04-01T00:00:00Z' WHERE user_realm='TENANT' AND user_id=41; PRAGMA query_only=ON");
        self::assertSame(SessionRevocationState::Recorded, $this->reader->inspect($expected));
        $this->context->clear();
        $this->tenant = $this->context->bind(8);
        self::assertSame(SessionRevocationState::ForeignBinding, $this->reader->inspect($expected));
        self::assertSame(SessionRevocationState::Missing, $this->reader->inspect($this->session()));
        self::assertSame(SessionRevocationState::Recorded, $this->reader->inspect($this->session(42)));
    }

    public function test_foreign_realm_or_ended_binding_is_denied_even_for_the_same_identifier(): void
    {
        $expected = $this->session();
        foreach ([new SessionBinding(UserRealm::Agent,$this->tenant,41,$this->reference),
            new SessionBinding(UserRealm::Saas,null,41,$this->reference)] as $other) {
            self::assertSame(SessionRevocationState::ForeignBinding, $this->reader->inspect($other));
        }
        $this->context->clear();
        $this->context->bind(7);
        self::assertSame(SessionRevocationState::ForeignBinding, $this->reader->inspect($expected));
        $this->context->clear();
        $this->expectException(MissingTenantContextException::class);
        $this->reader->inspect($expected);
    }

    public function test_an_old_visibility_row_does_not_reinstate_an_expired_or_revoked_server_session(): void
    {
        $expected = $this->session();
        $created = new DateTimeImmutable('2026-01-01T00:00:00Z');
        $now = $created->modify('+10 days');
        foreach ([new SessionObservation($expected,$created,$created,$now,$now,null),
            new SessionObservation($expected,$created,$created,$now->modify('+1 hour'),$now->modify('+1 hour'),$created)] as $session) {
            self::assertSame(SessionRevocationState::NoRecordedRevocation, $this->reader->inspect($expected));
            self::assertFalse($session->matchesAt($expected, $now));
        }
        $unseen = new SessionBinding(UserRealm::Tenant, $this->tenant, 41, hash('sha256', 'rotated reference'));
        self::assertSame(SessionRevocationState::Missing, $this->reader->inspect($unseen));
    }

    public function test_access_failure_ambiguous_records_and_non_exact_collation_do_not_confirm_a_result(): void
    {
        $expected = $this->session();
        $otherCase = new SessionBinding(UserRealm::Tenant, $this->tenant, 41, strtoupper($this->reference));
        self::assertSame(SessionRevocationState::Unavailable, $this->reader->inspect($otherCase));
        $this->pdo->exec("PRAGMA query_only=OFF; INSERT INTO public.user_sessions SELECT * FROM public.user_sessions WHERE user_realm='TENANT' AND user_id=41; PRAGMA query_only=ON");
        self::assertSame(SessionRevocationState::Unavailable, $this->reader->inspect($expected));
        $this->pdo->exec('PRAGMA query_only=OFF; DROP TABLE public.user_sessions; PRAGMA query_only=ON');
        self::assertSame(SessionRevocationState::Unavailable, $this->reader->inspect($expected));
        self::assertFalse($this->pdo->inTransaction());
    }

    public function test_an_uncommitted_revocation_cannot_be_observed(): void
    {
        $expected = $this->session();
        $this->pdo->exec("PRAGMA query_only=OFF; BEGIN; UPDATE public.user_sessions SET revoked_at='2026-02-02T00:00:00Z'");
        self::assertSame(SessionRevocationState::Unavailable, $this->reader->inspect($expected));
        $this->pdo->exec('ROLLBACK; PRAGMA query_only=ON');
        self::assertSame(SessionRevocationState::NoRecordedRevocation, $this->reader->inspect($expected));
    }

    public function test_rebinding_while_reading_a_projection_discards_its_result(): void
    {
        $this->pdo->sqliteCreateFunction('observed_marker', function (): ?string {
            $this->context->clear();
            $this->context->bind(7);
            return null;
        }, 0);
        $this->pdo->exec('PRAGMA query_only=OFF; ALTER TABLE public.user_sessions RENAME TO fixture_sessions; CREATE VIEW public.user_sessions AS SELECT user_realm,user_id,session_ref,observed_marker() AS revoked_at FROM fixture_sessions; PRAGMA query_only=ON');
        $this->expectException(LogicException::class);
        $this->reader->inspect($this->session());
    }
}
