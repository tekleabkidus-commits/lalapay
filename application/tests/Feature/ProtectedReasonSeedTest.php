<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSeedVerificationReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\ProtectedReasonSeedReader;
use App\Providers\OfflineTenantOnboardingServiceProvider;
use Illuminate\Database\Connection;
use Illuminate\Foundation\Application;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class ProtectedReasonSeedTest extends TestCase
{
    private SQLiteConnection $db;
    private TenantContext $context;

    protected function setUp(): void
    {
        $this->db = new SQLiteConnection(new PDO('sqlite::memory:'));
        $this->db->unprepared(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.tenants(id INTEGER PRIMARY KEY);
            INSERT INTO public.tenants VALUES (1),(2);
            CREATE TABLE public.tenant_withdrawal_reasons(tenant_id INTEGER, code TEXT COLLATE NOCASE, action TEXT, category TEXT,
                performance_impact TEXT DEFAULT 'NONE', active BOOLEAN DEFAULT 1, protected_by_saas BOOLEAN DEFAULT 1,
                version INTEGER DEFAULT 1, display_label TEXT);
            INSERT INTO public.tenant_withdrawal_reasons(tenant_id,code,action,category) VALUES
                (1,'ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT','CANCEL','PLAYER_DETAILS'),
                (1,'ACCOUNT_NOT_FOUND','CANCEL','PLAYER_DETAILS'),
                (1,'INVALID_ACCOUNT_NUMBER','CANCEL','PLAYER_DETAILS'),
                (1,'ROUTING_EXHAUSTED','CANCEL','SYSTEM'),
                (1,'AGENT_UNAVAILABLE_SYSTEM','REDIRECT','SYSTEM'),
                (1,'HOLD_HORIZON_SYSTEM','CANCEL','SYSTEM'),
                (1,'PLAYER_CANCELLED_SYSTEM','CANCEL','PLAYER_DETAILS'),
                (1,'PROVIDER_HOLD_REVOKED_SYSTEM','CANCEL','SYSTEM');
            INSERT INTO public.tenant_withdrawal_reasons SELECT 2,code,action,category,performance_impact,active,protected_by_saas,version,display_label
                FROM public.tenant_withdrawal_reasons WHERE tenant_id=1;
            SQL);
        $this->context = new TenantContext();
        $this->context->bind(1);
    }

    public static function observations(): iterable
    {
        yield 'custom label and later version' => ["UPDATE public.tenant_withdrawal_reasons SET display_label='Translated', version=4", SeedObservation::Verified];
        yield 'missing for bound tenant' => ['DELETE FROM public.tenant_withdrawal_reasons WHERE tenant_id=1', SeedObservation::Absent];
        yield 'previous release lacks addendum' => ["DELETE FROM public.tenant_withdrawal_reasons WHERE tenant_id=1 AND code='PLAYER_CANCELLED_SYSTEM'", SeedObservation::Failed];
        yield 'duplicate protected code' => ["INSERT INTO public.tenant_withdrawal_reasons SELECT * FROM public.tenant_withdrawal_reasons WHERE tenant_id=1 LIMIT 1", SeedObservation::Failed];
        yield 'disabled seed' => ['UPDATE public.tenant_withdrawal_reasons SET active=0', SeedObservation::Failed];
        yield 'unprotected seed' => ['UPDATE public.tenant_withdrawal_reasons SET protected_by_saas=0', SeedObservation::Failed];
        yield 'locked action differs' => ["UPDATE public.tenant_withdrawal_reasons SET action='CANCEL'", SeedObservation::Failed];
        yield 'wrong category' => ["UPDATE public.tenant_withdrawal_reasons SET category='SYSTEM'", SeedObservation::Failed];
        yield 'wrong impact' => ["UPDATE public.tenant_withdrawal_reasons SET performance_impact='NEGATIVE'", SeedObservation::Failed];
        yield 'case-insensitive lookup returned a different protected code' => ["UPDATE public.tenant_withdrawal_reasons SET code='player_cancelled_system' WHERE code='PLAYER_CANCELLED_SYSTEM'", SeedObservation::Failed];
        yield 'R-005 omits the category' => ["UPDATE public.tenant_withdrawal_reasons SET category='EXTERNAL' WHERE code='HOLD_HORIZON_SYSTEM'", SeedObservation::Verified];
        yield 'category absent' => ["UPDATE public.tenant_withdrawal_reasons SET category='' WHERE code='HOLD_HORIZON_SYSTEM'", SeedObservation::Failed];
        yield 'invalid version' => ['UPDATE public.tenant_withdrawal_reasons SET version=0', SeedObservation::Failed];
    }

    public function test_cancellation_version_requires_exact_protected_code_on_insensitive_collation(): void
    {
        $this->db->unprepared("UPDATE public.tenant_withdrawal_reasons SET code='player_cancelled_system'
            WHERE tenant_id=1 AND code='PLAYER_CANCELLED_SYSTEM'");
        $this->db->unprepared('PRAGMA query_only=ON');
        $reader = new ProtectedReasonSeedReader($this->context);
        self::assertSame(['PLAYER_CANCELLED_SYSTEM' => null, 'PROVIDER_HOLD_REVOKED_SYSTEM' => 1],
            $reader->cancellationVersions($this->db, $this->context->current()));
    }

    #[DataProvider('observations')]
    public function test_bound_seed_group_and_other_owner_gates(string $change, SeedObservation $expected): void
    {
        $this->db->unprepared($change);
        $this->db->unprepared('PRAGMA query_only=ON');
        $application = new Application();
        $application->instance(Connection::class, $this->db);
        $application->instance(TenantContext::class, $this->context);
        $application->register(OfflineTenantOnboardingServiceProvider::class);
        $result = $application->make(TenantSeedVerificationReader::class)->inspect();
        self::assertSame([OnboardingSeedGroup::ProtectedWithdrawalReasons], $result->groupsWith($expected));
        self::assertCount(2, $result->groupsWith(SeedObservation::Unverified));
        self::assertCount(4, $result->groupsWith(SeedObservation::Unavailable));
        self::assertFalse($result->verifiedFor($this->context->current()));
    }
}
