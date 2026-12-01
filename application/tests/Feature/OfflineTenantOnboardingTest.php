<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup as Group;
use App\Modules\Tenancy\Application\Contracts\SeedObservation as State;
use App\Modules\Tenancy\Infrastructure\Repositories\AdoptedPaymentMethodReader;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSeedVerificationReader;
use Illuminate\Database\Connection;
use Illuminate\Database\SQLiteConnection;
use LogicException;
use PDO;
use PHPUnit\Framework\TestCase;
use UnexpectedValueException;

final class OfflineTenantOnboardingTest extends TestCase
{
    private SQLiteConnection $db;
    private TenantContext $context;

    protected function setUp(): void
    {
        $this->db = new SQLiteConnection(new PDO('sqlite::memory:'));
        $this->db->unprepared(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.payment_methods_catalog(id INTEGER PRIMARY KEY, code TEXT);
            CREATE TABLE public.tenant_payment_methods(tenant_id INTEGER, id INTEGER, catalog_id INTEGER,
              deposit_enabled BOOLEAN, withdrawal_enabled BOOLEAN, maintenance BOOLEAN);
            INSERT INTO public.payment_methods_catalog VALUES (1,'METHOD-A'),(2,'METHOD-B'),(3,'UNADOPTED');
            INSERT INTO public.tenant_payment_methods VALUES (7,4,1,1,0,0),(8,4,2,0,1,1),(8,5,1,1,1,0);
            PRAGMA query_only=ON;
            SQL);
        $this->context = new TenantContext();
    }

    public function test_seed_review_distinguishes_absent_failed_and_unverified(): void
    {
        $binding = $this->context->bind(7);
        $reader = new TenantSeedVerificationReader($this->db, $this->context, [
            Group::MethodAdoption->name => function (Connection $db, TenantId $tenant) use ($binding): State {
                self::assertSame($this->db, $db);
                self::assertSame($binding, $tenant);
                self::assertTrue($db->getPdo()->inTransaction());
                return State::Verified;
            },
            Group::DefaultReasonTemplates->name => static fn (): State => State::Absent,
            Group::ReportCheckpoint->name => static fn (): State => State::Failed,
        ]);
        $result = $reader->inspect();
        self::assertFalse($result->verifiedFor($binding));
        self::assertSame([Group::MethodAdoption], $result->groupsWith(State::Verified));
        self::assertSame([Group::DefaultReasonTemplates], $result->groupsWith(State::Absent));
        self::assertSame([Group::ReportCheckpoint], $result->groupsWith(State::Failed));
        self::assertSame([Group::ProtectedWithdrawalReasons, Group::SettingsDefaults, Group::GrantBoundary,
            Group::BrandingDefaults], $result->groupsWith(State::Unverified));
    }

    public function test_all_seven_owner_checks_only_apply_to_the_observed_binding(): void
    {
        $binding = $this->context->bind(7);
        $checks = [];
        foreach (Group::cases() as $group) {
            $checks[$group->name] = static fn (): State => State::Verified;
        }
        $result = (new TenantSeedVerificationReader($this->db, $this->context, $checks))->inspect();
        self::assertTrue($result->verifiedFor($binding));
        $this->context->clear();
        self::assertFalse($result->verifiedFor($this->context->bind(7)));
    }

    public function test_rebound_owner_invalidates_the_whole_seed_review(): void
    {
        $this->context->bind(7);
        $reader = new TenantSeedVerificationReader($this->db, $this->context, [
            Group::ProtectedWithdrawalReasons->name => function (): State {
                $this->context->clear();
                $this->context->bind(7);
                return State::Verified;
            },
        ]);
        $this->expectException(LogicException::class);
        $reader->inspect();
    }

    public function test_current_method_binds_catalog_and_tenant_and_old_observation_survives_changes(): void
    {
        $reader = new AdoptedPaymentMethodReader($this->db, $this->context);
        $this->context->bind(7);
        $before = $reader->find(4);
        self::assertNotNull($before);
        self::assertSame('METHOD-A', $before->catalogCode);
        self::assertTrue($before->depositEnabled);
        self::assertFalse($before->withdrawalEnabled);
        self::assertFalse($before->maintenance);
        self::assertNull($reader->find(5));
        self::assertNull($reader->find(3));
        $this->db->unprepared('PRAGMA query_only=OFF; UPDATE public.tenant_payment_methods SET deposit_enabled=0 WHERE tenant_id=7; PRAGMA query_only=ON');
        self::assertFalse($reader->find(4)->depositEnabled);
        self::assertTrue($before->depositEnabled);
        $this->context->clear();
        $this->context->bind(8);
        $other = $reader->find(4);
        self::assertSame('METHOD-B', $other->catalogCode);
        self::assertTrue($other->maintenance);
        self::assertTrue($other->withdrawalEnabled);
    }

    public function test_invalid_method_flag_is_unavailable(): void
    {
        $this->context->bind(7);
        $this->db->unprepared("PRAGMA query_only=OFF; UPDATE public.tenant_payment_methods SET maintenance='broken'; PRAGMA query_only=ON");
        $this->expectException(UnexpectedValueException::class);
        (new AdoptedPaymentMethodReader($this->db, $this->context))->find(4);
    }

    public function test_malformed_owner_evidence_remains_visible_as_unverified(): void
    {
        $binding = $this->context->bind(7);
        $result = (new TenantSeedVerificationReader($this->db, $this->context, [
            Group::MethodAdoption->name => static fn (): string => 'misconfigured',
        ]))->inspect();
        self::assertSame(Group::cases(), $result->groupsWith(State::Unverified));
        self::assertFalse($result->verifiedFor($binding));
    }
}
