<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\CustomizedDeposits\Infrastructure\Repositories\DepositCapHistoryReader;
use App\Modules\Deposits\Infrastructure\Repositories\DepositDailyUsageReader;
use App\Modules\Deposits\Infrastructure\Repositories\DepositReservationSource;
use App\Modules\Limits\Domain\ValueObjects\AgentDailyAmountLimitKey;
use App\Modules\Limits\Infrastructure\Repositories\AgentDailyAmountOverrideReader;
use App\Modules\Tenancy\Domain\Models\HistoricalDayWindow;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSettingsHistory;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalDailyUsageReader;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use UnexpectedValueException;

final class TenantHistoricalLimitInputsTest extends TestCase
{
    private function connection(string $sql): SQLiteConnection
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec("ATTACH DATABASE ':memory:' AS public");
        $pdo->exec($sql);

        return new SQLiteConnection($pdo);
    }

    public function test_agent_limit_reader_counts_only_active_exact_tenant_agent_key_and_method_candidates(): void
    {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.agent_limit_overrides (
              tenant_id INTEGER, agent_id INTEGER, limit_key TEXT, active BOOLEAN, payment_method_id INTEGER, value TEXT, value_int INTEGER
            );
            INSERT INTO public.agent_limit_overrides VALUES
             (1,9,'deposit_daily_amount',1,70,'0.00',NULL), (1,9,'deposit_daily_amount',1,NULL,'200.99',NULL),
             (1,9,'deposit_daily_amount',0,70,'990.50',NULL), (2,9,'deposit_daily_amount',1,70,'999.99',NULL),
             (1,10,'deposit_daily_amount',1,70,'999.99',NULL), (1,9,'withdrawal_daily_amount',1,70,'888.00',NULL),
             (1,9,'deposit_daily_amount',1,71,'777.00',NULL);
            SQL);
        $context = new TenantContext;
        $tenant = $context->bind(1);
        $reader = new AgentDailyAmountOverrideReader($db, $context);

        $deposit = $reader->read(9, 70, AgentDailyAmountLimitKey::Deposit);
        self::assertSame($tenant, $deposit->tenant);
        self::assertSame(0, $deposit->method?->toMinor());
        self::assertSame(20099, $deposit->general?->toMinor());
        self::assertSame(88800, $reader->read(9, 70, AgentDailyAmountLimitKey::Withdrawal)->method?->toMinor());
        self::assertNull($reader->read(9, 70, AgentDailyAmountLimitKey::ManualDeposit)->method);
        self::assertNull($reader->read(9, null, AgentDailyAmountLimitKey::Deposit)->method);

        $db->statement("INSERT INTO public.agent_limit_overrides VALUES (1,9,'deposit_daily_amount',1,NULL,'2.99',NULL)");
        $this->expectException(UnexpectedValueException::class);
        $reader->read(9, 70, AgentDailyAmountLimitKey::Deposit);
    }

    public function test_recorded_day_uses_settings_effective_at_consumption_and_rejects_another_version(): void
    {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.tenant_settings_history (
              id INTEGER, tenant_id INTEGER, version INTEGER, timezone TEXT, effective_from TEXT,
              deposit_expiry_seconds INTEGER, agent_action_sla_seconds INTEGER, max_reassignments INTEGER
            );
            INSERT INTO public.tenant_settings_history VALUES
             (31,1,1,'Africa/Addis_Ababa','2026-11-01 00:00:00.000000+00:00',100,100,4),
             (32,1,2,'UTC','2026-12-01 21:00:00.000000+00:00',100,100,4),
             (40,2,1,'UTC','2026-12-01 00:00:00.000000+00:00',100,100,4);
            SQL);
        $context = new TenantContext;
        $tenant = $context->bind(1);
        $repo = new TenantSettingsHistory($db, $context);
        $zone = new DateTimeZone('Africa/Addis_Ababa');
        $start = new DateTimeImmutable('2026-11-30T21:00:00Z');
        $end = new DateTimeImmutable('2026-12-01T21:00:00Z');
        $window = new HistoricalDayWindow($tenant, 31, '2026-12-01', $zone, $start, $end);

        self::assertTrue($repo->coversDayAt($window, $start));
        self::assertTrue($repo->coversDayAt($window, $end->modify('-1 microsecond')));
        self::assertFalse($repo->coversDayAt($window, $end));
        self::assertFalse($repo->coversDayAt(new HistoricalDayWindow($tenant, 32, '2026-12-01', $zone, $start, $end), $start));

        $db->statement("UPDATE public.tenant_settings_history SET effective_from = '2026-11-01 00:00:00' WHERE tenant_id = 1 AND id = 31");
        $this->expectException(UnexpectedValueException::class);
        $repo->coversDayAt($window, $start);
    }

    public function test_original_deposit_amount_uses_original_day_and_releases_without_refunding_count(): void
    {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.deposit_requests (
              tenant_id INTEGER, id INTEGER, requested_amount TEXT, confirmed_amount TEXT, currency TEXT,
              status TEXT, customization_type TEXT
            );
            CREATE TABLE public.deposit_assignments (tenant_id INTEGER, deposit_id INTEGER, agent_id INTEGER, cap_day TEXT);
            INSERT INTO public.deposit_requests VALUES
             (1,1,'20.29','25.99','ETB','RECOVERY_PENDING','UPWARD'),
             (1,2,'20.01','15.55','ETB','PROVIDER_CREDIT_PENDING','DOWNWARD'),
             (1,3,'56.78',NULL,'ETB','PAYMENT_NOT_FOUND','NONE'),
             (1,4,'23.45','24.45','ETB','FAILED_PROVIDER','UPWARD'),
             (2,2,'999.90',NULL,'ETB','AGENT_ASSIGNED','NONE');
            INSERT INTO public.deposit_assignments VALUES
             (1,1,9,'2026-11-30'),(1,2,9,'2026-11-30'),(1,3,9,'2026-11-30'),
             (1,4,9,'2026-11-30'),(2,2,9,'2026-11-30');
            SQL);
        $context = new TenantContext;
        $context->bind(1);
        $reader = new DepositDailyUsageReader($db, $context);
        $day = $reader->read(9, '2026-11-30', 4);
        self::assertSame(3584, $day->retainedAmount->toMinor());
        self::assertSame(4, $day->assignmentCount);
        self::assertTrue($reader->read(9, '2026-12-01', 4)->retainedAmount->isZero());
    }

    public static function malformedConfirmation(): iterable
    {
        yield 'downward with no Phase A' => ['PAYMENT_SUBMITTED', 'DOWNWARD', '15.00'];
        yield 'not accepted with amount' => ['AWAITING_PAYMENT', 'NONE', '20.00'];
        yield 'mismatched exact' => ['CONFIRMED', 'NONE', '15.00'];
        yield 'non-increasing upward' => ['RECOVERY_PENDING', 'UPWARD', '20.00'];
    }

    #[DataProvider('malformedConfirmation')]
    public function test_deposit_fails_closed_on_unaccepted_or_inconsistent_confirmation(
        string $status,
        string $type,
        string $amount,
    ): void {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.deposit_requests (
              tenant_id INTEGER, id INTEGER, requested_amount TEXT, confirmed_amount TEXT, currency TEXT,
              status TEXT, customization_type TEXT
            );
            CREATE TABLE public.deposit_assignments (tenant_id INTEGER, deposit_id INTEGER, agent_id INTEGER, cap_day TEXT);
            INSERT INTO public.deposit_assignments VALUES (1,1,9,'2026-11-30');
            SQL);
        $db->insert("INSERT INTO public.deposit_requests VALUES (1,1,'20.00',?,'ETB',?,?)", [$amount, $status, $type]);
        $context = new TenantContext;
        $context->bind(1);

        $this->expectException(UnexpectedValueException::class);
        (new DepositDailyUsageReader($db, $context))->read(9, '2026-11-30', 4);
    }

    public function test_deposit_snapshot_composes_confirmation_delta_without_counting_assignment_twice(): void
    {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.deposit_requests (
              tenant_id INTEGER, id INTEGER, reference TEXT, requested_amount TEXT, confirmed_amount TEXT,
              currency TEXT, status TEXT, customization_type TEXT
            );
            CREATE TABLE public.deposit_assignments (tenant_id INTEGER, deposit_id INTEGER, agent_id INTEGER, cap_day TEXT);
            CREATE TABLE public.deposit_customization_metadata (
              tenant_id INTEGER, deposit_id INTEGER, agent_id INTEGER, delta_cap_day TEXT, customization_type TEXT,
              requested_amount TEXT, confirmed_amount TEXT, delta_cap_event_at TEXT,
              delta_cap_settings_history_id INTEGER, delta_cap_window_from TEXT, delta_cap_window_to TEXT
            );
            CREATE TABLE public.tenant_settings_history (
              id INTEGER, tenant_id INTEGER, version INTEGER, timezone TEXT, effective_from TEXT,
              deposit_expiry_seconds INTEGER, agent_action_sla_seconds INTEGER, max_reassignments INTEGER
            );
            INSERT INTO public.tenant_settings_history VALUES
             (31,1,1,'UTC','2026-11-01 00:00:00.000000+00:00',100,100,4),
             (41,2,1,'UTC','2026-11-01 00:00:00.000000+00:00',100,100,4);
            INSERT INTO public.deposit_requests VALUES
             (1,1,'deposit-1','20.29','25.99','ETB','RECOVERY_PENDING','UPWARD'),
             (1,2,'deposit-2','20.01','30.55','ETB','FAILED_PROVIDER','UPWARD'),
             (1,3,'deposit-3','56.78',NULL,'ETB','PAYMENT_SUBMITTED','NONE'),
             (1,4,'deposit-4','10.20','20.40','ETB','CONFIRMED','UPWARD'),
             (2,1,'unrelated','20.29','25.99','ETB','CONFIRMED','UPWARD');
            INSERT INTO public.deposit_assignments VALUES
             (1,1,9,'2026-11-30'),(1,2,9,'2026-11-30'),(1,3,9,'2026-12-01'),(1,4,9,'2026-12-01'),
             (2,1,9,'2026-11-30');
            INSERT INTO public.deposit_customization_metadata VALUES
             (1,1,9,'2026-12-01','UPWARD','20.29','25.99','2026-12-01T00:03:00Z',31,'2026-12-01T00:00:00Z','2026-12-02T00:00:00Z'),
             (1,2,9,'2026-12-01','UPWARD','20.01','30.55','2026-12-01T00:03:00Z',31,'2026-12-01T00:00:00Z','2026-12-02T00:00:00Z'),
             (1,4,9,'2026-12-01','UPWARD','10.20','20.40','2026-12-01T00:03:00Z',31,'2026-12-01T00:00:00Z','2026-12-02T00:00:00Z'),
             (2,1,9,'2026-12-01','UPWARD','20.29','25.99','2026-12-01T00:03:00Z',41,'2026-12-01T00:00:00Z','2026-12-02T00:00:00Z');
            PRAGMA query_only = ON;
            SQL);
        $context = new TenantContext;
        $context->bind(1);
        $reader = new DepositCapHistoryReader(
            new TenantReadSnapshot($db, $context),
            new DepositDailyUsageReader($db, $context),
            new DepositReservationSource($context),
            new TenantSettingsHistory($db, $context),
        );
        $original = $reader->read(9, '2026-11-30', 4);
        self::assertSame(2029, $original->retainedAmount->toMinor());
        self::assertSame(2, $original->assignmentCount);
        $confirmation = $reader->read(9, '2026-12-01', 4);
        self::assertSame(8288, $confirmation->retainedAmount->toMinor());
        self::assertSame(2, $confirmation->assignmentCount);

        foreach ([
            "UPDATE public.deposit_customization_metadata SET delta_cap_day = NULL WHERE tenant_id = 1 AND deposit_id = 1",
            "UPDATE public.deposit_customization_metadata SET delta_cap_day = '2026-11-30' WHERE tenant_id = 1 AND deposit_id = 1",
            "UPDATE public.deposit_customization_metadata SET delta_cap_settings_history_id = 41 WHERE tenant_id = 1 AND deposit_id = 1",
            "UPDATE public.deposit_customization_metadata SET agent_id = 19 WHERE tenant_id = 1 AND deposit_id = 1",
            "UPDATE public.deposit_customization_metadata SET delta_cap_event_at = '2026-12-01T00:03:00+99:00' WHERE tenant_id = 1 AND deposit_id = 1",
            "UPDATE public.deposit_customization_metadata SET delta_cap_event_at = '2026-12-01T00:03:00' WHERE tenant_id = 1 AND deposit_id = 1",
            "DELETE FROM public.deposit_customization_metadata WHERE tenant_id = 1 AND deposit_id = 1",
        ] as $corruption) {
            $db->statement('PRAGMA query_only = OFF');
            $db->statement($corruption);
            $db->statement('PRAGMA query_only = ON');
            try {
                $reader->read(9, '2026-12-01', 4);
                self::fail('Incomplete deposit metadata must not produce cap evidence.');
            } catch (UnexpectedValueException|\InvalidArgumentException $exception) {
                self::assertNotSame('', $exception->getMessage());
            }
            $db->statement('PRAGMA query_only = OFF');
            $db->delete("DELETE FROM public.deposit_customization_metadata WHERE tenant_id = 1 AND deposit_id = 1");
            $db->insert(<<<'SQL'
                INSERT INTO public.deposit_customization_metadata VALUES
                (1,1,9,'2026-12-01','UPWARD','20.29','25.99','2026-12-01T00:03:00Z',31,'2026-12-01T00:00:00Z','2026-12-02T00:00:00Z')
                SQL);
        }
    }

    public function test_withdrawal_repeat_assignee_cannot_release_original_amount(): void
    {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.withdrawal_requests (tenant_id INTEGER, id INTEGER, amount TEXT, currency TEXT, status TEXT);
            CREATE TABLE public.withdrawal_assignments (
              tenant_id INTEGER, withdrawal_id INTEGER, agent_id INTEGER, assignment_version INTEGER, cap_day TEXT, revoked_at TEXT
            );
            INSERT INTO public.withdrawal_requests VALUES (1,1,'12.34','ETB','CONFIRMED');
            INSERT INTO public.withdrawal_assignments VALUES
             (1,1,9,1,'2026-11-30','2026-12-01'),(1,1,9,2,'2026-12-01',NULL);
            SQL);
        $context = new TenantContext;
        $context->bind(1);

        $this->expectException(UnexpectedValueException::class);
        (new WithdrawalDailyUsageReader($db, $context))->read(9, '2026-11-30', 5);
    }

    public function test_withdrawal_amount_releases_redirect_and_terminal_unpaid_but_never_count(): void
    {
        $db = $this->connection(<<<'SQL'
            CREATE TABLE public.withdrawal_requests (tenant_id INTEGER, id INTEGER, amount TEXT, currency TEXT, status TEXT);
            CREATE TABLE public.withdrawal_assignments (
              tenant_id INTEGER, withdrawal_id INTEGER, agent_id INTEGER, assignment_version INTEGER, cap_day TEXT, revoked_at TEXT
            );
            INSERT INTO public.withdrawal_requests VALUES
             (1,1,'12.34','ETB','CONFIRMED'),(1,2,'3.21','ETB','PROVIDER_RELEASE_PENDING'),
             (1,3,'56.78','ETB','CANCELLED'),(1,4,'23.45','ETB','EXCEPTION_RESOLVED_UNPAID'),
             (1,5,'15.55','ETB','EXCEPTION_RESOLVED_CREDIT_AGENT'),(2,2,'999.90','ETB','CONFIRMED');
            INSERT INTO public.withdrawal_assignments VALUES
             (1,1,9,1,'2026-11-30','2026-12-01'),(1,1,12,2,'2026-12-01',NULL),
             (1,2,9,1,'2026-11-30','2026-11-30'),(1,3,9,1,'2026-11-30','2026-11-30'),
             (1,4,9,1,'2026-11-30',NULL),(1,5,9,1,'2026-11-30',NULL),
             (2,2,9,2,'2026-11-30',NULL);
            SQL);
        $context = new TenantContext;
        $context->bind(1);
        $reader = new WithdrawalDailyUsageReader($db, $context);
        $old = $reader->read(9, '2026-11-30', 5);
        self::assertSame(1876, $old->retainedAmount->toMinor());
        self::assertSame(5, $old->assignmentCount);
        $new = $reader->read(12, '2026-12-01', 5);
        self::assertSame(1234, $new->retainedAmount->toMinor());
        self::assertSame(1, $new->assignmentCount);

        $this->expectException(UnexpectedValueException::class);
        $reader->read(9, '2026-11-30', 4);
    }
}
