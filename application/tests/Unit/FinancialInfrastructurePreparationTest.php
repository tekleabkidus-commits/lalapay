<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitDisposition;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitEvidence;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialEventTime;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialRowLockOrder;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\HoldResolution;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerAppend;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\ReportCheckpointFloor;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;
use App\Modules\Limits\Domain\ValueObjects\DepositCapAdjustment;
use App\Modules\Limits\Domain\ValueObjects\DepositDailyLimit;
use App\Modules\Limits\Domain\ValueObjects\DepositDailyLimitSource;
use App\Modules\Tenancy\Domain\Models\HistoricalDayWindow;
use DateTimeImmutable;
use DateTimeZone;
use DomainException;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use TypeError;

final class FinancialInfrastructurePreparationTest extends TestCase
{
    private static function money(int $minor): Money
    {
        return Money::ofMinor($minor, Currency::ETB);
    }

    public function test_admitted_event_time_uses_primary_sample_or_checkpoint_floor_at_microsecond_precision(): void
    {
        $tenant = TenantId::fromInt(17);
        $checkpoint = new DateTimeImmutable('2026-12-01T00:00:00.100001+03:00');

        foreach (['21:00:00.100000' => '21:00:00.100001', '21:00:00.100001' => '21:00:00.100001',
            '21:00:00.100002' => '21:00:00.100002'] as $sample => $expected) {
            $time = FinancialEventTime::fromDatabaseObservations(
                $tenant, new DateTimeImmutable("2026-11-30T{$sample}Z"), TenantId::fromInt(17), $checkpoint,
            );
            self::assertSame($tenant, $time->tenant);
            self::assertSame($expected.' UTC', $time->instant->format('H:i:s.u e'));
        }
    }

    public function test_bootstrap_floor_admits_the_post_lock_time(): void
    {
        $tenant = TenantId::fromInt(3);
        $at = new DateTimeImmutable('2026-12-01T00:00:00.100001+03:00');
        $event = FinancialEventTime::fromDatabaseObservations($tenant, $at, $tenant, ReportCheckpointFloor::Bootstrap);
        self::assertSame('2026-11-30 21:00:00.100001 UTC', $event->instant->format('Y-m-d H:i:s.u e'));
    }

    public function test_missing_checkpoint_does_not_admit_a_bootstrap_event(): void
    {
        $tenant = TenantId::fromInt(3);
        $at = new DateTimeImmutable('2026-12-01T00:00:00Z');
        $this->expectException(TypeError::class);
        FinancialEventTime::fromDatabaseObservations($tenant, $at, $tenant, null);
    }

    public function test_admitted_event_rejects_another_tenants_checkpoint(): void
    {
        $at = new DateTimeImmutable('2026-12-01T00:00:00Z');
        $this->expectException(InvalidArgumentException::class);
        FinancialEventTime::fromDatabaseObservations(TenantId::fromInt(1), $at, TenantId::fromInt(2), $at);
    }

    public function test_row_group_order_deduplicates_bigints_without_reordering_by_transfer_direction(): void
    {
        $tenant = TenantId::fromInt(1);
        $lower = 9007199254740992;
        $higher = 9007199254740993;
        $low = new FloatAccountKey($tenant, $lower);
        $high = new FloatAccountKey($tenant, $higher);
        $order = new FinancialRowLockOrder($tenant, [$higher, $lower, $higher], [$high, $low, $high], [3, 2, 1, 2]);

        self::assertSame([$lower, $higher], $order->transactionIds);
        self::assertSame([$low, $high], $order->accounts);
        self::assertSame([1, 2, 3], $order->agentIds);
    }

    public function test_row_group_rejects_foreign_account_even_when_no_other_accounts_exist(): void
    {
        $this->expectException(InvalidArgumentException::class);
        new FinancialRowLockOrder(TenantId::fromInt(1), [], [new FloatAccountKey(TenantId::fromInt(2), 1)], []);
    }

    public function test_release_increases_available_and_finality_conversion_preserves_it(): void
    {
        $account = new FloatAccountKey(TenantId::fromInt(1), 1);
        $before = new FloatBalance(self::money(1000), self::money(100), self::money(500));
        $hold = self::money(300);
        $debit = new LedgerMovement($account, 3, LedgerEntryType::DepositDebit, self::money(-300), self::money(700));
        $released = HoldResolution::release($before, $hold);
        $converted = HoldResolution::convert($account, $before, $hold, $debit);

        self::assertSame(1000, $released->ledgerBalance->toMinor());
        self::assertSame(700, $released->available->toMinor());
        self::assertSame(700, $converted->ledgerBalance->toMinor());
        self::assertSame(200, $converted->activeHolds->toMinor());
        self::assertSame(400, $converted->available->toMinor());
    }

    public static function invalidConversion(): iterable
    {
        yield 'other account' => [2, LedgerEntryType::DepositDebit, -300, 700, 300];
        yield 'wrong type' => [1, LedgerEntryType::AdminDeduction, -300, 700, 300];
        yield 'wrong debit' => [1, LedgerEntryType::DepositDebit, -299, 701, 300];
        yield 'wrong balance after' => [1, LedgerEntryType::DepositDebit, -300, 701, 300];
        yield 'hold missing from total' => [1, LedgerEntryType::DepositDebit, -501, 499, 501];
    }

    #[DataProvider('invalidConversion')]
    public function test_invalid_hold_conversion_fails(int $id, LedgerEntryType $type, int $amount, int $after, int $hold): void
    {
        $tenant = TenantId::fromInt(1);
        $account = new FloatAccountKey($tenant, 1);
        $before = new FloatBalance(self::money(1000), self::money(100), self::money(500));
        $debit = new LedgerMovement(new FloatAccountKey($tenant, $id), 3, $type, self::money($amount), self::money($after));
        $this->expectException(DomainException::class);
        HoldResolution::convert($account, $before, self::money($hold), $debit);
    }

    public function test_confirmation_splits_consumption_by_immutable_historical_day_across_midnight(): void
    {
        $tenant = TenantId::fromInt(1);
        $zone = new DateTimeZone('Africa/Addis_Ababa');
        $assignment = new HistoricalDayWindow($tenant, 10, '2026-11-30', $zone,
            new DateTimeImmutable('2026-11-29T21:00:00Z'), new DateTimeImmutable('2026-11-30T21:00:00Z'));
        $confirmation = new HistoricalDayWindow($tenant, 11, '2026-12-01', $zone,
            new DateTimeImmutable('2026-11-30T21:00:00Z'), new DateTimeImmutable('2026-12-01T21:00:00Z'));
        $assignedAt = new DateTimeImmutable('2026-11-30T20:58:00Z');
        $confirmedAt = new DateTimeImmutable('2026-11-30T21:03:00Z');

        $up = DepositCapAdjustment::forConfirmation($assignment, $assignedAt, self::money(200000), $confirmation, $confirmedAt, self::money(250000));
        self::assertSame(200000, $up->assignmentAmount->toMinor());
        self::assertSame($assignment, $up->assignmentWindow);
        self::assertSame($confirmation, $up->increaseWindow);
        self::assertSame(50000, $up->increaseAmount->toMinor());
        self::assertTrue($up->increaseFits(self::money(50000)));
        self::assertFalse($up->increaseFits(self::money(40000)));

        $down = DepositCapAdjustment::forConfirmation($assignment, $assignedAt, self::money(200000), $confirmation, $confirmedAt, self::money(150000));
        self::assertSame(150000, $down->assignmentAmount->toMinor());
        self::assertSame($assignment, $down->assignmentWindow);
        self::assertNull($down->increaseWindow);
        self::assertTrue($down->increaseAmount->isZero());
        self::assertTrue($down->increaseFits(self::money(-1000)));
    }

    public function test_same_day_increase_uses_the_same_history_identity(): void
    {
        $tenant = TenantId::fromInt(1);
        $zone = new DateTimeZone('UTC');
        $start = new DateTimeImmutable('2026-11-30T00:00:00Z');
        $end = $start->modify('+1 day');
        $first = new HistoricalDayWindow($tenant, 10, '2026-11-30', $zone, $start, $end);
        $equivalent = new HistoricalDayWindow($tenant, 10, '2026-11-30', $zone, $start, $end);
        $event = $start->modify('+1 minute');
        $result = DepositCapAdjustment::forConfirmation($first, $start, self::money(200), $equivalent, $event, self::money(250));

        self::assertSame($equivalent, $result->increaseWindow);
        self::assertTrue($result->assignmentWindow->sameWindow($equivalent));
        self::assertSame(50, $result->increaseAmount->toMinor());
    }

    public static function untrustedCapWindows(): iterable
    {
        yield 'another tenant' => [2, 10, '+1 minute', '+2 minutes'];
        yield 'overlapping different revisions' => [1, 11, '+1 minute', '+2 minutes'];
        yield 'precedes assignment' => [1, 10, '+2 minutes', '+1 minute'];
        yield 'confirmation at exclusive end' => [1, 10, '+1 minute', '+1 day'];
    }

    #[DataProvider('untrustedCapWindows')]
    public function test_cap_windows_fail_closed(int $confirmTenant, int $confirmHistory, string $assignmentOffset, string $confirmationOffset): void
    {
        $zone = new DateTimeZone('UTC');
        $start = new DateTimeImmutable('2026-11-30T00:00:00Z');
        $end = $start->modify('+1 day');
        $first = new HistoricalDayWindow(TenantId::fromInt(1), 10, '2026-11-30', $zone, $start, $end);
        $second = new HistoricalDayWindow(TenantId::fromInt($confirmTenant), $confirmHistory, '2026-11-30', $zone, $start, $end);

        $this->expectException(DomainException::class);
        DepositCapAdjustment::forConfirmation(
            $first, $start->modify($assignmentOffset), self::money(200),
            $second, $start->modify($confirmationOffset), self::money(250),
        );
    }

    public function test_ambiguous_database_outcome_requires_primary_resolution_before_either_retry_or_return(): void
    {
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            FinancialCommitDisposition::fromEvidence(FinancialCommitEvidence::Unknown));
        self::assertSame(FinancialCommitDisposition::ReturnRecordedOutcome,
            FinancialCommitDisposition::fromEvidence(FinancialCommitEvidence::MatchingDurableOutcome));
        self::assertSame(FinancialCommitDisposition::RefuseConflictingIntent,
            FinancialCommitDisposition::fromEvidence(FinancialCommitEvidence::ConflictingDurableOutcome));
        self::assertSame(FinancialCommitDisposition::RetryFromAdmission,
            FinancialCommitDisposition::fromEvidence(FinancialCommitEvidence::RetryableDatabaseRollback));
        self::assertSame(FinancialCommitDisposition::ReturnRollbackFailure,
            FinancialCommitDisposition::fromEvidence(FinancialCommitEvidence::OtherConfirmedRollback));
    }

    public function test_deposit_daily_policy_resolves_levels_before_method_specificity_and_preserves_zero(): void
    {
        $sources = [
            DepositDailyLimitSource::AgentMethod,
            DepositDailyLimitSource::Agent,
            DepositDailyLimitSource::TenantMethod,
            DepositDailyLimitSource::Tenant,
            DepositDailyLimitSource::SaasMethod,
            DepositDailyLimitSource::Saas,
        ];
        $values = [self::money(0), self::money(900), self::money(800), self::money(700), self::money(600), self::money(500)];
        foreach ($sources as $position => $source) {
            $limit = DepositDailyLimit::resolve(...$values);
            self::assertNotNull($limit);
            self::assertSame($source, $limit->source);
            self::assertSame($values[$position], $limit->bound);
            $values[$position] = null;
        }
        self::assertNull(DepositDailyLimit::resolve(...$values));
    }

    public function test_invalid_winning_deposit_limit_does_not_fall_through(): void
    {
        $this->expectException(DomainException::class);
        DepositDailyLimit::resolve(null, self::money(-1), self::money(800), null, null, null);
    }

    public function test_append_preparation_uses_locked_head_and_available_or_exact_active_hold(): void
    {
        $account = new FloatAccountKey(TenantId::fromInt(1), 1);
        $empty = new FloatBalance(self::money(0), self::money(0), self::money(0));
        $opening = LedgerAppend::next($account, $empty, null, LedgerEntryType::AdminTopup, self::money(1000));
        $opening->assertFollows(null);
        self::assertSame(1, $opening->sequence);
        $before = new FloatBalance(self::money(1000), self::money(100), self::money(500));

        $deduction = LedgerAppend::next($account, $before, $opening, LedgerEntryType::AdminDeduction, self::money(-400));
        $deduction->assertFollows($opening);
        self::assertSame(2, $deduction->sequence);
        self::assertSame(600, $deduction->balanceAfter->toMinor());

        $finality = LedgerAppend::next($account, $before, $opening, LedgerEntryType::ManualDepositDebit, self::money(-500), self::money(500));
        $finality->assertFollows($opening);
        self::assertSame(500, $finality->balanceAfter->toMinor());
    }

    public static function invalidAppend(): iterable
    {
        yield 'cash debit exceeds AVAILABLE' => [1000, false, 1, LedgerEntryType::AdminDeduction, -401, null];
        yield 'held debit without hold' => [1000, false, 1, LedgerEntryType::DepositDebit, -300, null];
        yield 'held debit with incorrect hold' => [1000, false, 1, LedgerEntryType::DepositDebit, -300, 301];
        yield 'cash debit carrying a hold' => [1000, false, 1, LedgerEntryType::AdminDeduction, -300, 300];
        yield 'foreign ledger head' => [1000, true, 1, LedgerEntryType::AdminTopup, 300, null];
        yield 'projection drift' => [999, false, 1, LedgerEntryType::AdminTopup, 300, null];
        yield 'sequence exhausted' => [1000, false, PHP_INT_MAX, LedgerEntryType::AdminTopup, 300, null];
    }

    #[DataProvider('invalidAppend')]
    public function test_append_preparation_refuses_unverified_head_or_debit(
        int $previousBalance,
        bool $foreign,
        int $sequence,
        LedgerEntryType $type,
        int $amount,
        ?int $held,
    ): void {
        $account = new FloatAccountKey(TenantId::fromInt(1), 1);
        $before = new FloatBalance(self::money(1000), self::money(100), self::money(500));
        $previous = new LedgerMovement(
            new FloatAccountKey(TenantId::fromInt($foreign ? 2 : 1), 1), $sequence, LedgerEntryType::AdminTopup,
            self::money($previousBalance), self::money($previousBalance),
        );
        $this->expectException(DomainException::class);
        LedgerAppend::next($account, $before, $previous, $type, self::money($amount), $held === null ? null : self::money($held));
    }

    public function test_staff_operation_identity_is_the_tenant_and_exact_reference(): void
    {
        $uuid = '91af3d0b-34d7-473a-8999-cc322e25fb10';
        $reference = new StaffOperationReference(TenantId::fromInt(1), $uuid);

        self::assertTrue($reference->equals(new StaffOperationReference(TenantId::fromInt(1), $uuid)));
        self::assertFalse($reference->equals(new StaffOperationReference(TenantId::fromInt(2), $uuid)));
        $upper = new StaffOperationReference(TenantId::fromInt(1), strtoupper($uuid));
        self::assertTrue($reference->equals($upper));
        self::assertSame($uuid, $upper->uuid);
        $this->expectException(InvalidArgumentException::class);
        new StaffOperationReference(TenantId::fromInt(1), 'unregistered value');
    }
}
