<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Domain\Models\HistoricalDayWindow;
use App\Modules\Tenancy\Domain\ValueObjects\TenantStatus;
use App\Modules\Tenancy\Infrastructure\Repositories\CurrentTenantRepository;
use App\Modules\Tenancy\Infrastructure\Repositories\TenantSettingsHistory;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\SQLiteConnection;
use InvalidArgumentException;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;
use UnexpectedValueException;

#[RequiresPhpExtension('pdo_sqlite')]
final class TenancyDomainReadTest extends TestCase
{
    private SQLiteConnection $db;
    private TenantContext $context;
    private CurrentTenantRepository $profiles;
    private TenantSettingsHistory $history;

    protected function setUp(): void
    {
        $this->db = new SQLiteConnection(new PDO('sqlite::memory:'));
        $this->db->unprepared(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.currencies(code TEXT PRIMARY KEY, enabled BOOLEAN, minor_units INTEGER);
            CREATE TABLE public.tenants(id INTEGER PRIMARY KEY, public_ref TEXT, name TEXT, status TEXT, operating_currency TEXT);
            CREATE TABLE public.tenant_settings_history(
                tenant_id INTEGER, id INTEGER, version INTEGER, timezone TEXT, effective_from TEXT,
                deposit_expiry_seconds INTEGER, agent_action_sla_seconds INTEGER, max_reassignments INTEGER
            );
            INSERT INTO public.currencies VALUES ('ETB',1,2),('USD',0,2);
            INSERT INTO public.tenants VALUES (7,'company-a','Company A','ACTIVE','ETB'),(8,'company-b','Company B','SUSPENDED','USD');
            INSERT INTO public.tenant_settings_history VALUES
              (7,1,1,'UTC','2025-01-01 00:00:00.000000+00:00',600,30,2),
              (8,1,1,'UTC','2025-01-10 00:00:00.000000+00:00',1200,45,4),
              (7,2,2,'Africa/Addis_Ababa','2025-02-01 00:00:00.000050+00:00',800,40,3);
            PRAGMA query_only = ON;
            SQL);
        $this->context = new TenantContext();
        $this->profiles = new CurrentTenantRepository($this->db, $this->context);
        $this->history = new TenantSettingsHistory($this->db, $this->context);
    }

    public function test_bound_profile_and_money_come_from_the_current_tenant_and_catalog(): void
    {
        $this->context->run(7, function (): void {
            $profile = $this->profiles->current();
            self::assertSame(7, $profile->id->value);
            self::assertSame('company-a', $profile->publicRef);
            self::assertSame('Company A', $profile->name);
            self::assertSame(TenantStatus::Active, $profile->status);
            self::assertSame('ETB', $profile->operatingCurrency);
            $money = $this->profiles->moneyFromWire(['amount' => '1.20', 'currency' => 'ETB']);
            self::assertSame(120, $money->toMinor());
        });
        $this->context->bind(8);
        self::assertSame('USD', $this->profiles->current()->operatingCurrency);
        $this->expectException(UnexpectedValueException::class);
        $this->profiles->moneyFromWire(['amount' => '1.20', 'currency' => 'ETB']);
    }

    public static function catalogFaults(): iterable
    {
        yield 'missing tenant' => ['DELETE FROM public.tenants WHERE id=7'];
        yield 'missing reference' => ["DELETE FROM public.currencies WHERE code='ETB'"];
        yield 'disabled' => ["UPDATE public.currencies SET enabled=0 WHERE code='ETB'"];
        yield 'unknown catalog code' => ["INSERT INTO public.currencies VALUES ('ZZZ',1,2); UPDATE public.tenants SET operating_currency='ZZZ' WHERE id=7"];
        yield 'unsupported currency enabled' => ["UPDATE public.currencies SET enabled=1 WHERE code='USD'; UPDATE public.tenants SET operating_currency='USD' WHERE id=7"];
        yield 'too many minor units' => ["UPDATE public.currencies SET minor_units=3 WHERE code='ETB'"];
        yield 'too few minor units' => ["UPDATE public.currencies SET minor_units=1 WHERE code='ETB'"];
        yield 'malformed scale' => ["UPDATE public.currencies SET minor_units='2x' WHERE code='ETB'"];
    }

    #[DataProvider('catalogFaults')]
    public function test_unusable_catalog_never_parses_money(string $change): void
    {
        $this->db->unprepared('PRAGMA query_only = OFF');
        $this->db->unprepared($change);
        $this->db->unprepared('PRAGMA query_only = ON');
        $this->context->bind(7);
        $this->expectException(UnexpectedValueException::class);
        $this->profiles->moneyFromWire(['amount' => '1.20', 'currency' => 'ETB']);
    }

    public static function invalidWire(): iterable
    {
        yield 'short scale' => [['amount' => '1.2', 'currency' => 'ETB']];
        yield 'wire number' => [['amount' => 12, 'currency' => 'ETB']];
        yield 'different currency' => [['amount' => '1.20', 'currency' => 'USD']];
        yield 'missing currency' => [['amount' => '1.20']];
    }

    #[DataProvider('invalidWire')]
    public function test_money_uses_the_shared_wire_contract(array $wire): void
    {
        $this->context->bind(7);
        $this->expectException(InvalidArgumentException::class);
        $this->profiles->moneyFromWire($wire);
    }

    public function test_settings_versions_bind_at_the_inclusive_start_and_exclude_the_next_instant(): void
    {
        $this->context->bind(7);
        self::assertNull($this->history->at(new DateTimeImmutable('2024-12-31Z')));
        $old = $this->history->at(new DateTimeImmutable('2025-02-01T03:00:00.000049+03:00'));
        $new = $this->history->at(new DateTimeImmutable('2025-02-01T03:00:00.000050+03:00'));
        self::assertSame([1, 'UTC', 600, 30, 2], [$old->version, $old->timezone->getName(),
            $old->depositExpirySeconds, $old->agentActionSlaSeconds, $old->maxReassignments]);
        self::assertEquals($new->effectiveFrom, $old->effectiveTo);
        self::assertEquals($new->effectiveFrom, $new->boundAt);
        self::assertSame([2, 'Africa/Addis_Ababa', 800, 40, 3], [$new->version, $new->timezone->getName(),
            $new->depositExpirySeconds, $new->agentActionSlaSeconds, $new->maxReassignments]);
        self::assertNull($new->effectiveTo);
        $this->context->clear();
        $this->context->bind(8);
        $foreign = $this->history->at($old->boundAt);
        self::assertSame(1, $foreign->historyId);
        self::assertSame(1200, $foreign->depositExpirySeconds);
        self::assertNull($foreign->effectiveTo);
    }

    public function test_history_accepts_native_integer_columns_returned_as_strings(): void
    {
        $this->db->getPdo()->setAttribute(PDO::ATTR_STRINGIFY_FETCHES, true);
        $this->context->bind(7);
        $version = $this->history->at(new DateTimeImmutable('2025-02-02Z'));
        self::assertSame([2, 800, 40, 3], [$version->version, $version->depositExpirySeconds,
            $version->agentActionSlaSeconds, $version->maxReassignments]);
    }

    public function test_duplicate_effective_instants_fail_closed(): void
    {
        $this->db->unprepared('PRAGMA query_only=OFF; INSERT INTO public.tenant_settings_history
            SELECT * FROM public.tenant_settings_history WHERE tenant_id=7 AND version=2; PRAGMA query_only=ON');
        $this->context->bind(7);
        $this->expectException(UnexpectedValueException::class);
        $this->history->at(new DateTimeImmutable('2025-02-02Z'));
    }

    public static function readers(): iterable
    {
        yield 'profile' => ['profile'];
        yield 'settings' => ['settings'];
        yield 'wire' => ['wire'];
    }

    #[DataProvider('readers')]
    public function test_all_read_paths_require_a_binding(string $reader): void
    {
        $this->expectException(MissingTenantContextException::class);
        $this->read($reader);
    }

    #[DataProvider('readers')]
    public function test_rebound_same_numeric_tenant_cannot_receive_a_prior_execution_read(string $reader): void
    {
        $this->context->bind(7);
        $this->db->beforeExecuting(function (): void {
            $this->context->clear();
            $this->context->bind(7);
        });
        $this->expectException(\LogicException::class);
        $this->expectExceptionMessage('execution unit has ended');
        $this->read($reader);
    }

    private function read(string $reader): mixed
    {
        return match ($reader) {
            'profile' => $this->profiles->current(),
            'settings' => $this->history->at(new DateTimeImmutable('2025-02-02Z')),
            'wire' => $this->profiles->moneyFromWire(['amount' => '1.20', 'currency' => 'ETB']),
        };
    }

    public function test_lifecycle_entry_recovery_and_transition_matrix(): void
    {
        $targets = [
            'ACTIVE' => ['SUSPENDED', 'OFFBOARDING'],
            'SUSPENDED' => ['ACTIVE', 'OFFBOARDING'],
            'OFFBOARDING' => ['TERMINATED'],
            'TERMINATED' => [],
        ];
        foreach (TenantStatus::cases() as $status) {
            self::assertSame($status === TenantStatus::Active, $status->acceptsNewPaymentOrTransfer());
            self::assertSame($status !== TenantStatus::Terminated, $status->permitsRecoveryAndWindDown());
            foreach (TenantStatus::cases() as $next) {
                self::assertSame(in_array($next->value, $targets[$status->value], true), $status->canTransitionTo($next));
            }
        }
    }

    public static function dstDays(): iterable
    {
        yield 'spring forward' => ['2025-03-09', 23];
        yield 'fall back' => ['2025-11-02', 25];
    }

    #[DataProvider('dstDays')]
    public function test_stored_day_membership_respects_dst_and_half_open_bounds(string $day, int $hours): void
    {
        $zone = new DateTimeZone('America/New_York');
        $from = new DateTimeImmutable($day, $zone);
        $to = $from->modify('+1 day');
        $tenant = TenantId::fromInt(7);
        $window = new HistoricalDayWindow($tenant, 1, $day, $zone, $from, $to);
        $next = new HistoricalDayWindow($tenant, 2, $to->format('Y-m-d'), $zone, $to, $to->modify('+1 day'));
        self::assertSame($hours * 3600, $to->getTimestamp() - $from->getTimestamp());
        self::assertSame($window, HistoricalDayWindow::covering($tenant, [$window, $next], $to->modify('-1 microsecond')));
        self::assertSame($next, HistoricalDayWindow::covering($tenant, [$window, $next], $to));
        self::assertNull(HistoricalDayWindow::covering($tenant, [$window, $next], $next->to));
    }

    public function test_local_label_is_checked_in_the_stored_timezone(): void
    {
        $this->expectException(InvalidArgumentException::class);
        new HistoricalDayWindow(TenantId::fromInt(7), 1, '2025-01-01', new DateTimeZone('Africa/Addis_Ababa'),
            new DateTimeImmutable('2025-01-01T00:00:00Z'), new DateTimeImmutable('2025-01-02T00:00:00Z'));
    }

    public static function invalidSchedules(): iterable
    {
        yield 'gap' => [7, '2025-01-02', '+1 microsecond'];
        yield 'overlap' => [7, '2025-01-02', '-1 microsecond'];
        yield 'duplicate day' => [7, '2025-01-01', '+0 seconds'];
        yield 'other tenant' => [8, '2025-01-02', '+0 seconds'];
    }

    #[DataProvider('invalidSchedules')]
    public function test_invalid_later_window_invalidates_observation(int $tenantId, string $day, string $offset): void
    {
        $tenant = TenantId::fromInt(7);
        $zone = new DateTimeZone('UTC');
        $start = new DateTimeImmutable('2025-01-01Z');
        $boundary = $start->modify('+1 day');
        $first = new HistoricalDayWindow($tenant, 1, '2025-01-01', $zone, $start, $boundary);
        $this->expectException(InvalidArgumentException::class);
        $next = new HistoricalDayWindow(TenantId::fromInt($tenantId), 2, $day, $zone,
            $boundary->modify($offset), $boundary->modify('+1 day'));
        HistoricalDayWindow::covering($tenant, [$first, $next], $start);
    }
}
