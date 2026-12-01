<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Limits\Domain\ValueObjects\PlayerDailyCountKey;
use App\Modules\Limits\Infrastructure\Repositories\PlayerDailyConsumptionReader;
use App\Modules\Reporting\Infrastructure\Repositories\StoredDayWindowReader;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSettingsHistory;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use UnexpectedValueException;

final class StoredPlayerConsumptionTest extends TestCase
{
    private SQLiteConnection $db;
    private TenantContext $context;
    private TenantId $tenant;

    protected function setUp(): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.statement_day_windows (tenant_id INTEGER, day TEXT, timezone TEXT, settings_history_id INTEGER, window_from TEXT, window_to TEXT);
            CREATE TABLE public.tenant_settings_history (id INTEGER, tenant_id INTEGER, version INTEGER, timezone TEXT, effective_from TEXT,
                deposit_expiry_seconds INTEGER, agent_action_sla_seconds INTEGER, max_reassignments INTEGER);
            CREATE TABLE public.cap_consumptions (tenant_id INTEGER, subject_realm TEXT, subject_id INTEGER, player_ref_id INTEGER, staff_user_id INTEGER,
                limit_key TEXT, origin_kind TEXT, origin_id INTEGER, origin_event_version INTEGER, event_at TEXT, settings_history_id INTEGER,
                window_kind TEXT, cap_day TEXT, window_from TEXT, window_to TEXT, consumed_count INTEGER, consumed_amount TEXT, currency TEXT);
            INSERT INTO public.tenant_settings_history VALUES (4,3,1,'America/New_York','2026-01-01 00:00:00.000000+00:00',10,10,1);
            SQL);
        $this->db = new SQLiteConnection($pdo);
        $this->context = new TenantContext();
        $this->tenant = $this->context->bind(3);
    }

    private function seed(string $day, string $from, string $to, string $event, PlayerDailyCountKey $key): void
    {
        $this->db->insert("INSERT INTO public.statement_day_windows VALUES (3,?,'America/New_York',4,?,?)", [$day,$from,$to]);
        $this->db->insert("INSERT INTO public.cap_consumptions VALUES (3,'PLAYER',8,8,NULL,?,?,91,2,?,4,'DAILY',?,?,?,1,NULL,NULL)",
            [$key->value, $key->originKind(), $event, $day, $from, $to]);
    }

    private function observed(string $event, PlayerDailyCountKey $key = PlayerDailyCountKey::UnpaidDepositCreation, int $budget = 4): bool
    {
        $this->db->getPdo()->exec('PRAGMA query_only=ON');
        $schedule = new StoredDayWindowReader($this->context, new TenantSettingsHistory($this->db, $this->context), $budget);
        $reader = new PlayerDailyConsumptionReader($this->db, $this->context, $schedule);
        try {
            return $reader->matches($this->tenant, 8, $key, 91, 2, new DateTimeImmutable($event));
        } finally {
            $this->db->getPdo()->exec('PRAGMA query_only=OFF');
        }
    }

    public static function dst(): iterable
    {
        yield '23 hours including lower bound' => ['2026-03-08', '2026-03-08T05:00:00Z','2026-03-09T04:00:00Z','2026-03-08T05:00:00Z', PlayerDailyCountKey::UnpaidDepositCreation];
        yield '25 hours including last microsecond' => ['2026-11-01','2026-11-01T04:00:00Z','2026-11-02T05:00:00Z','2026-11-02T04:59:59.999999Z', PlayerDailyCountKey::AcceptedWithdrawalCancel];
    }

    #[DataProvider('dst')]
    public function test_actual_dst_membership_is_half_open(string $day, string $from, string $to, string $event, PlayerDailyCountKey $key): void
    {
        $this->seed($day, $from, $to, $event, $key);
        self::assertTrue($this->observed($event, $key));
        self::assertFalse($this->observed('2026-01-01T00:00:00Z', $key));
        $this->db->update('UPDATE public.cap_consumptions SET event_at=?', [$to]);
        self::assertFalse($this->observed($to, $key));
    }

    public static function invalidRows(): iterable
    {
        yield ['DELETE FROM public.statement_day_windows'];
        yield ["UPDATE public.statement_day_windows SET tenant_id=4"];
        yield ["UPDATE public.statement_day_windows SET window_from='2026-03-08T06:00:00Z'"];
        yield ["UPDATE public.statement_day_windows SET timezone='UTC'"];
        yield ["UPDATE public.statement_day_windows SET settings_history_id=80"];
        yield ['INSERT INTO public.statement_day_windows SELECT * FROM public.statement_day_windows'];
        yield ["INSERT INTO public.statement_day_windows VALUES (3,'2026-03-06','America/New_York',4,'2026-03-06T05:00:00Z','2026-03-07T05:00:00Z')"];
        yield ["UPDATE public.cap_consumptions SET player_ref_id=9"];
        yield ["UPDATE public.cap_consumptions SET tenant_id=4"];
        yield ["UPDATE public.cap_consumptions SET staff_user_id=9"];
        yield ["UPDATE public.cap_consumptions SET origin_event_version=3"];
        yield ["UPDATE public.cap_consumptions SET origin_kind='WITHDRAWAL_REQUEST'"];
        yield ["UPDATE public.cap_consumptions SET consumed_amount='1.00',currency='ETB'"];
        yield ["UPDATE public.cap_consumptions SET window_to='2026-03-09T04:00:00+99:00'"];
        yield ["UPDATE public.cap_consumptions SET consumed_count=2"];
        yield ["UPDATE public.cap_consumptions SET settings_history_id=123"];
        yield ["UPDATE public.cap_consumptions SET window_kind='ROLLING'"];
        yield ['INSERT INTO public.cap_consumptions SELECT * FROM public.cap_consumptions'];
    }

    #[DataProvider('invalidRows')]
    public function test_malformed_or_missing_accepted_membership_fails_closed(string $sql): void
    {
        $this->seed('2026-03-08','2026-03-08T05:00:00Z','2026-03-09T04:00:00Z','2026-03-08T18:03:02Z',PlayerDailyCountKey::UnpaidDepositCreation);
        $this->db->statement($sql);
        self::assertFalse($this->observed('2026-03-08T18:03:02Z'));
    }

    public function test_duplicate_effective_instants_with_different_offsets_are_ambiguous(): void
    {
        $this->seed('2026-03-08','2026-03-08T05:00:00Z','2026-03-09T04:00:00Z','2026-03-08T18:03:02Z',PlayerDailyCountKey::UnpaidDepositCreation);
        $this->db->statement("INSERT INTO public.tenant_settings_history VALUES (7,3,2,'UTC','2025-12-31T19:00:00-05:00',10,10,1)");
        $this->expectException(UnexpectedValueException::class);
        $this->observed('2026-03-08T18:03:02Z');
    }

    public function test_westward_shift_cannot_duplicate_yesterdays_label(): void
    {
        $this->seed('2026-03-08','2026-03-08T05:00:00Z','2026-03-09T04:00:00Z','2026-03-08T18:03:02Z',PlayerDailyCountKey::UnpaidDepositCreation);
        $this->db->statement("INSERT INTO public.tenant_settings_history VALUES (8,3,2,'America/Los_Angeles','2026-03-09T04:00:00Z',10,10,1)");
        $this->db->statement("INSERT INTO public.statement_day_windows VALUES (3,'2026-03-08','America/Los_Angeles',8,'2026-03-09T04:00:00Z','2026-03-09T07:00:00Z')");
        self::assertFalse($this->observed('2026-03-08T18:03:02Z'));
    }

    public function test_stored_eastward_transition_uses_old_membership_then_the_new_version(): void
    {
        $this->seed('2026-03-08','2026-03-08T05:00:00Z','2026-03-09T04:00:00Z','2026-03-08T18:03:02Z',PlayerDailyCountKey::UnpaidDepositCreation);
        $this->db->statement("INSERT INTO public.tenant_settings_history VALUES (7,3,2,'UTC','2026-03-09 04:00:00.000000+00:00',10,10,1)");
        $this->db->statement("INSERT INTO public.statement_day_windows VALUES (3,'2026-03-09','UTC',7,'2026-03-09T04:00:00Z','2026-03-10T00:00:00Z')");
        self::assertTrue($this->observed('2026-03-08T18:03:02Z'));
        $this->db->statement("UPDATE public.cap_consumptions SET cap_day='2026-03-09', settings_history_id=7,
            window_from='2026-03-09T04:00:00Z',window_to='2026-03-10T00:00:00Z',event_at='2026-03-09T04:00:00Z'");
        self::assertTrue($this->observed('2026-03-09T04:00:00Z'));
        $this->expectException(UnexpectedValueException::class);
        $this->observed('2026-03-09T04:00:00Z', budget: 1);
    }
}
