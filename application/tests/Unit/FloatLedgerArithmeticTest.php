<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\CurrencyMismatch;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Domain\ValueObjects\ExposureConversion;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use DomainException;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Random\Engine\Mt19937;
use Random\Randomizer;

final class FloatLedgerArithmeticTest extends TestCase
{
    private static function money(int $minor): Money
    {
        return Money::ofMinor($minor, Currency::ETB);
    }

    private static function account(int $tenantId = 1, int $id = 1): FloatAccountKey
    {
        return new FloatAccountKey(TenantId::fromInt($tenantId), $id);
    }

    /** Oracle from database/03 §4 and backend/04 §6, independent of enum implementation. */
    public static function signs(): iterable
    {
        $types = [
            'DEPOSIT_DEBIT' => [-1], 'MANUAL_DEPOSIT_DEBIT' => [-1], 'ADMIN_DEDUCTION' => [-1],
            'ADJUSTMENT_DEBIT' => [-1], 'TRANSFER_OUT' => [-1], 'WITHDRAWAL_CREDIT' => [1],
            'ADMIN_TOPUP' => [1], 'COMMISSION_CREDIT' => [1], 'ADJUSTMENT_CREDIT' => [1],
            'WITHDRAWAL_EXCEPTION_CREDIT' => [1], 'TRANSFER_IN' => [1], 'REVERSAL' => [-1, 1],
        ];
        foreach ($types as $type => $signs) {
            foreach ([-1, 0, 1] as $amount) {
                yield $type.' '.$amount => [$type, $amount, in_array($amount, $signs, true)];
            }
        }
    }

    #[DataProvider('signs')]
    public function test_closed_entry_catalog_has_the_required_direction_and_available_rule(string $name, int $minor, bool $valid): void
    {
        $type = LedgerEntryType::from($name);
        $amount = self::money($minor);
        if (!$valid) {
            $this->expectException(DomainException::class);
        }
        new LedgerMovement(self::account(), 10, $type, $amount, self::money(9));
        $guarded = $minor < 0 && in_array($name, ['ADMIN_DEDUCTION', 'ADJUSTMENT_DEBIT', 'TRANSFER_OUT', 'REVERSAL'], true);
        self::assertSame($guarded, $type->requiresAvailableForPosting($amount));
    }

    public function test_replay_property_uses_independent_integer_sum(): void
    {
        $account = self::account();
        $random = new Randomizer(new Mt19937(465));
        $balance = 0;
        $previous = null;
        for ($sequence = 1; $sequence < 251; ++$sequence) {
            $minor = $random->getInt(1, 99999);
            $isDebit = $minor <= $balance && $random->getInt(0, 1) === 0;
            $signed = $isDebit ? -$minor : $minor;
            $balance += $signed;
            $current = new LedgerMovement($account, $sequence,
                $isDebit ? LedgerEntryType::AdminDeduction : LedgerEntryType::AdminTopup,
                self::money($signed), self::money($balance));
            $current->assertFollows($previous);
            $previous = $current;
        }
        self::assertSame($balance, $previous->balanceAfter->toMinor());
    }

    public function test_four_balances_and_full_debit_including_reversal(): void
    {
        $balance = new FloatBalance(self::money(10000), self::money(3000), self::money(2000));
        self::assertSame(5000, $balance->available->toMinor());
        self::assertTrue($balance->canReserve(self::money(5000)));
        self::assertFalse($balance->canReserve(self::money(5001)));
        self::assertSame(12, count(LedgerEntryType::cases()));
    }

    public static function conversions(): array
    {
        // Ledger, active exposures (including this deposit), active holds, this exposure, new hold, released, extra, fits.
        return [
            'exact with no residual funds' => [100, 80, 20, 80, 80, 0, 0, true],
            'downward with other commitments' => [100, 60, 40, 50, 40, 10, 0, true],
            'upward at limit' => [100, 60, 30, 40, 50, 0, 10, true],
            'upward short by one' => [100, 60, 31, 40, 50, 0, 10, false],
        ];
    }

    #[DataProvider('conversions')]
    public function test_confirmed_hold_spends_only_the_increment(int $ledger, int $active, int $holds, int $old, int $new,
        int $released, int $extra, bool $fits): void
    {
        $balance = new FloatBalance(self::money($ledger), self::money($active), self::money($holds));
        $swap = ExposureConversion::between(self::money($old), self::money($new));
        self::assertSame($released, $swap->released->toMinor());
        self::assertSame($extra, $swap->additional->toMinor());
        self::assertSame($old + $extra, $new + $released);
        self::assertSame($fits, $swap->fits($balance));
        if ($fits) {
            $converted = new FloatBalance(self::money($ledger), self::money($active - $old), self::money($holds + $new));
            self::assertSame($balance->available->toMinor() + $released - $extra, $converted->available->toMinor());
        }
    }

    public function test_account_lock_order_is_direction_independent_and_preserves_bigint_distinctions(): void
    {
        $low = self::account(4, 9007199254740992);
        $high = self::account(4, 9007199254740993);
        self::assertSame([$low, $high], FloatAccountKey::inLockOrder($high, $low, $high));
        self::assertSame([$low, $high], FloatAccountKey::inLockOrder($low, $high));
    }

    public static function invalidMovementsAndBalances(): iterable
    {
        $zero = self::money(0);
        $one = self::money(1);
        $two = self::money(2);
        $negative = self::money(-1);
        $usd = Money::ofMinor(1, Currency::USD);
        $a = self::account();
        $first = new LedgerMovement($a, 1, LedgerEntryType::AdminTopup, $one, $one);
        yield [fn () => (new LedgerMovement($a, 1, LedgerEntryType::AdminTopup, $one, $two))->assertFollows(null), DomainException::class];
        yield [fn () => (new LedgerMovement($a, 2, LedgerEntryType::AdminTopup, $one, $one))->assertFollows(null), DomainException::class];
        foreach ([self::account(1, 2), self::account(2, 1)] as $other) {
            yield [fn () => (new LedgerMovement($other, 2, LedgerEntryType::AdminTopup, $one, $two))->assertFollows($first), DomainException::class];
        }
        foreach ([1, 3] as $sequence) {
            yield [fn () => (new LedgerMovement($a, $sequence, LedgerEntryType::AdminTopup, $one, $two))->assertFollows($first), DomainException::class];
        }
        yield [fn () => (new LedgerMovement($a, 2, LedgerEntryType::AdminTopup, $one, $one))->assertFollows($first), DomainException::class];
        yield [fn () => new LedgerMovement($a, 0, LedgerEntryType::AdminTopup, $one, $one), DomainException::class];
        yield [fn () => new LedgerMovement($a, 1, LedgerEntryType::AdminTopup, $one, $negative), DomainException::class];
        yield [fn () => new LedgerMovement($a, 1, LedgerEntryType::AdminTopup, $usd, $one), DomainException::class];
        yield [fn () => new LedgerMovement($a, 1, LedgerEntryType::AdminTopup, $usd, $usd), DomainException::class];
        yield [fn () => new FloatBalance($usd, $usd, $usd), DomainException::class];
        yield [fn () => ExposureConversion::between($usd, $usd), DomainException::class];
        yield [fn () => new FloatBalance($one, $one, $one), DomainException::class];
        foreach ([[$negative, $zero, $zero], [$one, $negative, $zero], [$one, $zero, $negative]] as $components) {
            yield [fn () => new FloatBalance(...$components), DomainException::class];
        }
        yield [fn () => new FloatBalance($one, $usd, $zero), CurrencyMismatch::class];
        yield [fn () => (new FloatBalance($one, $zero, $zero))->canReserve($negative), DomainException::class];
        yield [fn () => (new FloatBalance($one, $zero, $zero))->canReserve($zero), DomainException::class];
        yield [fn () => ExposureConversion::between($one, $negative), DomainException::class];
        yield [fn () => ExposureConversion::between($zero, $two), DomainException::class];
        yield [fn () => ExposureConversion::between($one, $usd), CurrencyMismatch::class];
        yield [fn () => ExposureConversion::between($two, $one)->fits(new FloatBalance($two, $one, $zero)), DomainException::class];
        yield [fn () => FloatAccountKey::inLockOrder($a, self::account(2)), InvalidArgumentException::class];
        yield [fn () => self::account(1, 0), InvalidArgumentException::class];
    }

    #[DataProvider('invalidMovementsAndBalances')]
    public function test_inconsistent_or_unscoped_inputs_are_rejected(callable $operation, string $error): void
    {
        $this->expectException($error);
        $operation();
    }
}
