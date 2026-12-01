<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\SeedObservation as State;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use App\Modules\Tenancy\Domain\Models\OnboardingSeedVerification;
use App\Modules\Tenancy\Domain\ValueObjects\OnboardingSeedGroup as Group;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSeedVerificationReader;
use App\Providers\OfflineTenantOnboardingServiceProvider;
use Illuminate\Database\Connection;
use Illuminate\Database\SQLiteConnection;
use Illuminate\Foundation\Application;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class OnboardingOwnerIntegrationTest extends TestCase
{
    private SQLiteConnection $db;
    private TenantContext $context;
    private TenantId $bound;
    private const SETTINGS = [
        'version' => 1, 'effective_from' => '2026-01-01T00:00:00Z', 'timezone' => 'Africa/Addis_Ababa',
        'deposit_expiry_seconds' => 1200, 'agent_action_sla_seconds' => 90, 'max_reassignments' => 2,
        'player_withdrawal_cancels_per_day' => 3, 'funding_request_review_sla_seconds' => 14400, 'funding_full_cashout_only' => false,
        'min_hold_headroom_seconds' => 900, 'withdrawal_accept_sla_seconds' => 300, 'withdrawal_processing_sla_seconds' => 900,
        'withdrawal_routing_retry_seconds' => 30, 'withdrawal_routing_max_window_seconds' => 600,
    ];

    protected function setUp(): void
    {
        $this->db = new SQLiteConnection(new PDO('sqlite::memory:'));
        $this->db->unprepared(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.tenants(id INTEGER PRIMARY KEY);
            INSERT INTO public.tenants VALUES(7),(8);
            CREATE TABLE public.tenant_settings_history(tenant_id INTEGER, id INTEGER, version INTEGER, effective_from TEXT, timezone TEXT,
                deposit_expiry_seconds INTEGER, agent_action_sla_seconds INTEGER, max_reassignments INTEGER,
                player_withdrawal_cancels_per_day INTEGER, funding_request_review_sla_seconds INTEGER, funding_full_cashout_only BOOLEAN,
                min_hold_headroom_seconds INTEGER, withdrawal_accept_sla_seconds INTEGER, withdrawal_processing_sla_seconds INTEGER,
                withdrawal_routing_retry_seconds INTEGER, withdrawal_routing_max_window_seconds INTEGER);
            INSERT INTO public.tenant_settings_history VALUES(7,11,1,'2026-01-01T00:00:00Z','Africa/Addis_Ababa',1200,90,2,3,14400,0,900,300,900,30,600);
            CREATE TABLE public.tenant_settings AS SELECT tenant_id,version,timezone,deposit_expiry_seconds,agent_action_sla_seconds,
                max_reassignments,player_withdrawal_cancels_per_day,funding_request_review_sla_seconds,funding_full_cashout_only,
                min_hold_headroom_seconds,withdrawal_accept_sla_seconds,withdrawal_processing_sla_seconds,withdrawal_routing_retry_seconds,
                withdrawal_routing_max_window_seconds FROM public.tenant_settings_history;
            CREATE TABLE public.tenant_branding(tenant_id INTEGER, brand_name TEXT, primary_color TEXT, updated_at TEXT);
            INSERT INTO public.tenant_branding VALUES(7,'Example','#123456',NULL);
            CREATE TABLE public.payment_methods_catalog(id INTEGER, code TEXT);
            INSERT INTO public.payment_methods_catalog VALUES(1,'METHOD-A'),(2,'METHOD-B');
            CREATE TABLE public.tenant_payment_methods(id INTEGER, tenant_id INTEGER, catalog_id INTEGER,
                deposit_enabled BOOLEAN, withdrawal_enabled BOOLEAN, maintenance BOOLEAN);
            INSERT INTO public.tenant_payment_methods VALUES(11,7,1,0,1,1),(11,8,2,1,1,0);
            CREATE TABLE public.tenant_withdrawal_reasons(tenant_id INTEGER, code TEXT, active BOOLEAN, version INTEGER,
                protected_by_saas BOOLEAN, category TEXT, action TEXT, performance_impact TEXT);
            INSERT INTO public.tenant_withdrawal_reasons VALUES
                (7,'AGENT_UNABLE_TO_PROCESS',1,1,0,'AGENT','REDIRECT','NEGATIVE'),
                (7,'TENANT_METHOD',1,1,0,'AGENT','REDIRECT','NONE'),
                (7,'TENANT_OUTAGE',1,1,0,'EXTERNAL','CANCEL','NONE');
            CREATE TABLE public.report_closure_checkpoints(tenant_id INTEGER, safe_through TEXT, generation INTEGER, latest_capture_id TEXT);
            INSERT INTO public.report_closure_checkpoints VALUES(7,'-infinity',0,NULL);
            CREATE TABLE public.report_captures(id TEXT, tenant_id INTEGER, checkpoint_generation INTEGER, horizon TEXT);
            CREATE TABLE public.platform_grant_boundaries(permission_id INTEGER UNIQUE);
            INSERT INTO public.platform_grant_boundaries VALUES(1);
            SQL);
        $this->context = new TenantContext();
        $this->bound = $this->context->bind(7);
    }

    private function intent(?TenantId $binding = null, string $reference = 'original', ?array $methods = ['METHOD-A']): TenantSeedIntent
    {
        return new TenantSeedIntent($binding ?? $this->bound, $reference, 'v1', 'TENANT_METHOD', 'TENANT_OUTAGE', $methods,
            self::SETTINGS, ['brand_name' => 'Example', 'primary_color' => '#123456']);
    }

    private function inspect(?TenantSeedIntent $original): OnboardingSeedVerification
    {
        $this->db->unprepared('PRAGMA query_only=ON');
        $app = new Application();
        $app->instance(Connection::class, $this->db);
        $app->instance(TenantContext::class, $this->context);
        if ($original !== null) {
            $app->instance(TenantSeedIntent::class, $original);
        }
        $app->register(OfflineTenantOnboardingServiceProvider::class);
        return $app->make(TenantSeedVerificationReader::class)->inspect();
    }

    public function test_owner_evidence_is_joined_without_granting_the_unresolved_ceiling_or_activation(): void
    {
        $result = $this->inspect($this->intent());
        self::assertSame([Group::DefaultReasonTemplates, Group::SettingsDefaults, Group::MethodAdoption, Group::BrandingDefaults,
            Group::ReportCheckpoint], $result->groupsWith(State::Verified));
        self::assertSame([Group::GrantBoundary], $result->groupsWith(State::Unverified));
        self::assertFalse($result->verifiedFor($this->bound));
    }

    public static function changes(): iterable
    {
        yield 'reason configuration editable after seeding' => ["UPDATE public.tenant_withdrawal_reasons SET version=2,active=0", Group::DefaultReasonTemplates, State::Incomplete];
        yield 'wrong original reason' => ["UPDATE public.tenant_withdrawal_reasons SET action='CANCEL' WHERE code='AGENT_UNABLE_TO_PROCESS'", Group::DefaultReasonTemplates, State::Inconsistent];
        yield 'missing one reason' => ["DELETE FROM public.tenant_withdrawal_reasons WHERE code='TENANT_METHOD'", Group::DefaultReasonTemplates, State::Incomplete];
        yield 'absent template set' => ['DELETE FROM public.tenant_withdrawal_reasons', Group::DefaultReasonTemplates, State::Absent];
        yield 'invalid template type' => ["UPDATE public.tenant_withdrawal_reasons SET active='?'", Group::DefaultReasonTemplates, State::Malformed];
        yield 'settings missing initial history' => ['DELETE FROM public.tenant_settings_history', Group::SettingsDefaults, State::Incomplete];
        yield 'earliest instant malformed' => ["UPDATE public.tenant_settings_history SET effective_from='2026-01-01T00:00:00+16:00'", Group::SettingsDefaults, State::Malformed];
        yield 'same initial instant with SQL representation' => ["UPDATE public.tenant_settings_history SET effective_from='2026-01-01 03:00:00+03'", Group::SettingsDefaults, State::Verified];
        yield 'current row lacks matching version' => ['UPDATE public.tenant_settings SET version=99', Group::SettingsDefaults, State::Inconsistent];
        yield 'current row differs from corresponding immutable version' => ['UPDATE public.tenant_settings SET agent_action_sla_seconds=5', Group::SettingsDefaults, State::Inconsistent];
        yield 'settings absent' => ['DELETE FROM public.tenant_settings; DELETE FROM public.tenant_settings_history', Group::SettingsDefaults, State::Absent];
        yield 'current config legitimately changed' => ["UPDATE public.tenant_settings SET version=2,agent_action_sla_seconds=60,timezone='UTC'; INSERT INTO public.tenant_settings_history VALUES (7,12,2,'2026-02-01T00:00:00Z','UTC',1200,60,2,3,14400,0,900,300,900,30,600)", Group::SettingsDefaults, State::Verified];
        yield 'duplicate initial history' => ['INSERT INTO public.tenant_settings_history SELECT * FROM public.tenant_settings_history', Group::SettingsDefaults, State::Inconsistent];
        yield 'bad initial timezone' => ["UPDATE public.tenant_settings_history SET timezone='Mars'", Group::SettingsDefaults, State::Malformed];
        yield 'initial data mismatch' => ['UPDATE public.tenant_settings_history SET deposit_expiry_seconds=100', Group::SettingsDefaults, State::Inconsistent];
        yield 'unknown method table' => ['DROP TABLE public.tenant_payment_methods', Group::MethodAdoption, State::Unavailable];
        yield 'foreign tenant method only' => ['DELETE FROM public.tenant_payment_methods WHERE tenant_id=7', Group::MethodAdoption, State::Absent];
        yield 'dangling catalog' => ['DELETE FROM public.payment_methods_catalog WHERE id=1', Group::MethodAdoption, State::Inconsistent];
        yield 'duplicate method' => ['INSERT INTO public.tenant_payment_methods SELECT * FROM public.tenant_payment_methods WHERE tenant_id=7', Group::MethodAdoption, State::Inconsistent];
        yield 'bad method flag' => ["UPDATE public.tenant_payment_methods SET maintenance='yes'", Group::MethodAdoption, State::Malformed];
        yield 'other method only' => ['UPDATE public.tenant_payment_methods SET catalog_id=2 WHERE tenant_id=7', Group::MethodAdoption, State::Incomplete];
        yield 'branding changed' => ["UPDATE public.tenant_branding SET brand_name='Updated'", Group::BrandingDefaults, State::Incomplete];
        yield 'branding unsafe' => ["UPDATE public.tenant_branding SET brand_name='<img src=x>'", Group::BrandingDefaults, State::Malformed];
        yield 'unknown branding storage field' => ['ALTER TABLE public.tenant_branding ADD arbitrary_field TEXT', Group::BrandingDefaults, State::Incomplete];
        yield 'all configured branding absent' => ['UPDATE public.tenant_branding SET primary_color=NULL,brand_name=NULL', Group::BrandingDefaults, State::Incomplete];
        yield 'R-005 column missing on both views' => ['ALTER TABLE public.tenant_settings DROP COLUMN withdrawal_routing_retry_seconds; ALTER TABLE public.tenant_settings_history DROP COLUMN withdrawal_routing_retry_seconds', Group::SettingsDefaults, State::Incomplete];
        yield 'R-005 not present in current' => ['ALTER TABLE public.tenant_settings DROP COLUMN min_hold_headroom_seconds', Group::SettingsDefaults, State::Incomplete];
        yield 'R-005 malformed' => ["UPDATE public.tenant_settings_history SET withdrawal_routing_retry_seconds='bad'", Group::SettingsDefaults, State::Malformed];
        yield 'missing branding' => ['DELETE FROM public.tenant_branding', Group::BrandingDefaults, State::Absent];
        yield 'duplicate branding' => ['INSERT INTO public.tenant_branding SELECT * FROM public.tenant_branding', Group::BrandingDefaults, State::Inconsistent];
        yield 'missing checkpoint' => ['DELETE FROM public.report_closure_checkpoints', Group::ReportCheckpoint, State::Absent];
        yield 'checkpoint without capture' => ["UPDATE public.report_closure_checkpoints SET generation=1,safe_through='2026-01-01T00:00:00Z',latest_capture_id='00000000-0000-0000-0000-000000000001'", Group::ReportCheckpoint, State::Inconsistent];
        yield 'finite bootstrap' => ["UPDATE public.report_closure_checkpoints SET safe_through='2026-01-01T00:00:00Z'", Group::ReportCheckpoint, State::Inconsistent];
        yield 'advanced with bad stored offset' => ["UPDATE public.report_closure_checkpoints SET generation=1,safe_through='2026-01-01T00:00:00+99:00',latest_capture_id='00000000-0000-0000-0000-000000000001'; INSERT INTO public.report_captures VALUES('00000000-0000-0000-0000-000000000001',7,1,'2026-01-01T00:00:00+99:00')", Group::ReportCheckpoint, State::Malformed];
        yield 'orphan capture' => ["DELETE FROM public.report_closure_checkpoints; INSERT INTO public.report_captures VALUES('00000000-0000-0000-0000-000000000001',7,1,'2026-01-01T00:00:00Z')", Group::ReportCheckpoint, State::Inconsistent];
    }

    #[DataProvider('changes')]
    public function test_observations_do_not_promote_partial_or_corrupt_groups(string $sql, Group $group, State $state): void
    {
        $this->db->unprepared($sql);
        $result = $this->inspect($this->intent());
        self::assertContains($group, $result->groupsWith($state));
        self::assertFalse($result->verifiedFor($this->bound));
    }

    public function test_advanced_checkpoint_is_preserved_and_never_presented_as_an_initial_seed(): void
    {
        $this->db->unprepared(<<<'SQL'
            UPDATE public.report_closure_checkpoints SET generation=1,safe_through='2026-01-01T00:00:00Z',latest_capture_id='00000000-0000-0000-0000-000000000001';
            INSERT INTO public.report_captures VALUES('00000000-0000-0000-0000-000000000001',7,1,'2026-01-01T03:00:00+03:00');
            SQL);
        $result = $this->inspect($this->intent());
        self::assertSame([Group::ReportCheckpoint], $result->groupsWith(State::Advanced));
        self::assertNotContains(Group::ReportCheckpoint, $result->missingForRetry($this->bound, $this->intent()));
    }

    public function test_missing_immutable_expectations_are_explicit(): void
    {
        $result = $this->inspect(null);
        self::assertSame([Group::DefaultReasonTemplates, Group::SettingsDefaults, Group::MethodAdoption, Group::GrantBoundary,
            Group::BrandingDefaults], $result->groupsWith(State::Unverified));
        self::assertSame([], $result->missingForRetry($this->bound, $this->intent()));
    }

    public function test_only_identical_accepted_intent_can_inspect_missing_retry_candidates(): void
    {
        $this->db->unprepared('DELETE FROM public.tenant_branding');
        $result = $this->inspect($this->intent());
        self::assertSame([Group::ProtectedWithdrawalReasons, Group::BrandingDefaults], $result->missingForRetry($this->bound, $this->intent()));
        self::assertSame([], $result->missingForRetry($this->bound, $this->intent(reference: 'other')));
        self::assertSame([], $result->missingForRetry($this->bound, $this->intent(methods: [])));
        self::assertSame([], $result->missingForRetry(TenantId::fromInt(7), $this->intent()));
    }

    public function test_different_tenant_intent_never_recovers_the_bound_tenant(): void
    {
        $result = $this->inspect($this->intent(TenantId::fromInt(8)));
        self::assertCount(7, $result->groupsWith(State::Unavailable));
        self::assertSame([], $result->missingForRetry($this->bound, $this->intent()));
    }

    public function test_missing_tenant_cannot_report_its_children_as_absent(): void
    {
        $this->db->unprepared('DELETE FROM public.tenants WHERE id=7');
        $result = $this->inspect($this->intent());
        self::assertCount(7, $result->groupsWith(State::Unavailable));
        self::assertSame([], $result->missingForRetry($this->bound, $this->intent()));
    }

    public function test_unavailable_tenant_table_leaves_no_open_transaction_or_retryable_absences(): void
    {
        $this->db->unprepared('DROP TABLE public.tenants');
        $result = $this->inspect($this->intent());
        self::assertCount(7, $result->groupsWith(State::Unavailable));
        self::assertSame([], $result->missingForRetry($this->bound, $this->intent()));
        self::assertSame(0, $this->db->transactionLevel());
        self::assertFalse($this->db->getPdo()->inTransaction());
    }

    public function test_empty_method_selection_has_no_persisted_receipt_to_verify(): void
    {
        $this->db->unprepared('DELETE FROM public.tenant_payment_methods WHERE tenant_id=7');
        $result = $this->inspect($this->intent(methods: []));
        self::assertContains(Group::MethodAdoption, $result->groupsWith(State::Unverified));
    }

    public function test_bootstrap_after_unknown_history_never_becomes_an_ordinary_retry(): void
    {
        $this->db->unprepared('DELETE FROM public.report_closure_checkpoints');
        $result = $this->inspect($this->intent());
        self::assertContains(Group::ReportCheckpoint, $result->groupsWith(State::Absent));
        self::assertNotContains(Group::ReportCheckpoint, $result->missingForRetry($this->bound, $this->intent()));
    }
}
