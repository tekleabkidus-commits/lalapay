<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType as Type;
use App\Modules\FloatLedger\Domain\ValueObjects\OutstandingObligation;
use App\Modules\FloatLedger\Domain\ValueObjects\RecoveryProjection;
use App\Modules\FloatLedger\Domain\ValueObjects\ReversibleOriginal;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffFloatMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\TransferProjection;
use DateTimeImmutable;
use DomainException;
use OverflowException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class FloatOperationProjectionTest extends TestCase
{
    private static function amount(int $minor): Money
    {
        return Money::ofMinor($minor, Currency::ETB);
    }

    private static function snapshot(int $book, int $exposure = 0, int $holds = 0, int $tenant = 1, int $account = 1): AccountFloatSnapshot
    {
        return new AccountFloatSnapshot(new FloatAccountKey(TenantId::fromInt($tenant), $account),
            new FloatBalance(self::amount($book), self::amount($exposure), self::amount($holds)));
    }

    private static function debt(AccountFloatSnapshot $a, int $id, int $amount, string $instant, ?int $originalId = null): OutstandingObligation
    {
        return new OutstandingObligation($a->account, $id, $originalId ?? $id, new DateTimeImmutable($instant), self::amount($amount));
    }

    public static function staff(): array
    {
        return [
            [Type::AdminTopup, null, null, 60], [Type::AdminDeduction, null, null, 40],
            [Type::AdjustmentCredit, 'CASE', null, 60], [Type::AdjustmentDebit, 'CASE', null, 40],
            [Type::CommissionCredit, null, 'period', 60],
        ];
    }

    #[DataProvider('staff')]
    public function test_manual_amounts_preserve_commitments(Type $type, ?string $evidence, ?string $period, int $expectedBook): void
    {
        $before = self::snapshot(50, 30, 10);
        $movement = new StaffFloatMovement($type, self::amount(10), 'reviewed', $evidence, $period);
        $after = $movement->project($before);
        self::assertSame($expectedBook, $after->balance->ledgerBalance->toMinor());
        self::assertSame($expectedBook - 40, $after->balance->available->toMinor());
        self::assertSame(10, $before->balance->available->toMinor());
    }

    public static function invalidStaff(): array
    {
        return [
            [Type::CommissionCredit, 1, 'run', null, '  '],
            [Type::AdjustmentDebit, 1, 'correction', '', null],
            [Type::AdjustmentCredit, 1, 'correction', null, null],
            [Type::AdminTopup, 1, ' ', null, null],
            [Type::AdminDeduction, -1, 'deduct', null, null],
            [Type::CommissionCredit, 0, 'run', null, 'period'],
            [Type::Reversal, 1, 'correct', 'case', null],
            [Type::TransferOut, 1, 'transfer', null, null],
        ];
    }

    #[DataProvider('invalidStaff')]
    public function test_manual_input_rejects_ineligible_shapes(Type $type, int $amount, string $reason, ?string $evidence, ?string $period): void
    {
        $this->expectException(DomainException::class);
        new StaffFloatMovement($type, self::amount($amount), $reason, $evidence, $period);
    }

    public function test_deduction_above_available_is_rejected(): void
    {
        $this->expectException(DomainException::class);
        (new StaffFloatMovement(Type::AdminDeduction, self::amount(11), 'collection'))->project(self::snapshot(100, 90));
    }

    public function test_direct_debit_uses_full_available_and_credit_reversal_can_fit_with_zero_available(): void
    {
        $balance = self::snapshot(100, 70, 20);
        $credit = new ReversibleOriginal($balance->account, 3, Type::AdminTopup, self::amount(11));
        self::assertNull($credit->directBalanceAfter($balance));
        self::assertSame(0, $credit->directBalanceAfter(self::snapshot(101, 70, 20))?->balance->available->toMinor());
        $debit = new ReversibleOriginal($balance->account, 5, Type::DepositDebit, self::amount(-25));
        self::assertSame(25, $debit->directBalanceAfter(self::snapshot(100, 90, 10))?->balance->available->toMinor());
    }

    public static function excludedOriginals(): array
    {
        return [[Type::TransferOut, -20], [Type::TransferIn, 20], [Type::Reversal, -10], [Type::Reversal, 10]];
    }

    #[DataProvider('excludedOriginals')]
    public function test_generic_reversal_excludes_transfer_and_reversal_originals(Type $type, int $signed): void
    {
        $this->expectException(DomainException::class);
        new ReversibleOriginal(self::snapshot(100)->account, 5, $type, self::amount($signed));
    }

    public function test_original_cannot_be_evaluated_for_another_tenant_with_the_same_account_id(): void
    {
        $original = new ReversibleOriginal(self::snapshot(100)->account, 5, Type::AdminTopup, self::amount(25));
        $this->expectException(DomainException::class);
        $original->directBalanceAfter(self::snapshot(100, tenant: 2));
    }

    public function test_credit_first_then_recover_full_oldest_prefix_including_tied_instants_and_large_ids(): void
    {
        $current = self::snapshot(500, 250, 250);
        $small = self::debt($current, 9007199254740993, 150, '2026-10-02T03:00:00.000002+03:00');
        $large = self::debt($current, 9007199254740992, 400, '2026-10-02T00:00:00.000002Z');
        $later = self::debt($current, 1, 100, '2026-10-02T00:00:00.000003Z');
        $credit = new StaffFloatMovement(Type::AdminTopup, self::amount(399), 'incoming');
        $first = RecoveryProjection::evaluate($credit->project($current), $later, $small, $large);
        self::assertSame([], $first->recoverable);
        self::assertSame($large, $first->stoppedAt);
        self::assertSame(899, $first->after->balance->ledgerBalance->toMinor());
        $secondCredit = new StaffFloatMovement(Type::CommissionCredit, self::amount(151), 'monthly', commissionPeriodReference: 'period');
        $second = RecoveryProjection::evaluate($secondCredit->project($first->after), $later, $small, $large);
        self::assertSame([$large, $small], $second->recoverable);
        self::assertSame($later, $second->stoppedAt);
        self::assertSame(550, $second->before->balance->available->toMinor());
        self::assertSame(0, $second->after->balance->available->toMinor());
        self::assertSame(500, $second->after->balance->ledgerBalance->toMinor());
    }

    public function test_existing_available_funds_explicit_evaluation_without_a_credit(): void
    {
        $existing = self::snapshot(501, 400, 100);
        $debt = self::debt($existing, 3, 1, '2026-01-01Z');
        $result = RecoveryProjection::evaluate($existing, $debt);
        self::assertSame([$debt], $result->recoverable);
        self::assertNull($result->stoppedAt);
        self::assertSame(500, $result->after->balance->ledgerBalance->toMinor());
        $none = RecoveryProjection::evaluate($existing);
        self::assertSame($existing, $none->after);
        self::assertNull($none->stoppedAt);
    }

    public static function invalidQueue(): array
    {
        return [[2, 1, 2, 2], [1, 2, 2, 2], [1, 1, 1, 2], [1, 1, 2, 1]];
    }

    #[DataProvider('invalidQueue')]
    public function test_invalid_identity_even_after_a_stop_is_rejected(int $tenant, int $account, int $id, int $original): void
    {
        $current = self::snapshot(0);
        $first = self::debt($current, 1, 1, '2026-01-01Z');
        $other = self::debt(self::snapshot(0, tenant: $tenant, account: $account), $id, 1, '2026-01-02Z', $original);
        $this->expectException(DomainException::class);
        RecoveryProjection::evaluate($current, $first, $other);
    }

    public function test_transfer_pair_conserves_float_and_recipient_recovery_is_separate(): void
    {
        $source = self::snapshot(400, 90, 10, account: 22);
        $recipient = self::snapshot(100, 60, 40);
        $debt = self::debt($recipient, 1, 300, '2026-01-01Z');
        $pair = TransferProjection::between($source, $recipient, self::amount(300));
        self::assertSame(100, $pair->sourceAfter->balance->ledgerBalance->toMinor());
        self::assertSame(400, $pair->recipientAfter->balance->ledgerBalance->toMinor());
        self::assertSame(0, $pair->sourceAfter->balance->available->toMinor());
        $recovery = RecoveryProjection::evaluate($pair->recipientAfter, $debt);
        self::assertSame(100, $recovery->after->balance->ledgerBalance->toMinor());
        self::assertSame([$debt], $recovery->recoverable);
    }

    public static function invalidPairs(): array
    {
        return [[1, 1, 1], [2, 2, 1], [1, 2, 11], [1, 2, -1], [1, 2, 0]];
    }

    #[DataProvider('invalidPairs')]
    public function test_ineligible_arithmetic_pair_is_rejected(int $tenant, int $account, int $amount): void
    {
        $this->expectException(DomainException::class);
        TransferProjection::between(self::snapshot(100, 90), self::snapshot(10, tenant: $tenant, account: $account), self::amount($amount));
    }

    public function test_credit_to_full_recipient_has_no_partial_effect_on_source(): void
    {
        $source = self::snapshot(1);
        $recipient = self::snapshot(999999999999999999, account: 2);
        try {
            TransferProjection::between($source, $recipient, self::amount(1));
            self::fail('Expected recipient overflow.');
        } catch (OverflowException) {
            self::assertSame(1, $source->balance->available->toMinor());
        }
    }
}
