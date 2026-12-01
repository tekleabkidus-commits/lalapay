<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\CustomizedDeposits\Infrastructure\Repositories\ReceiptCustomizationReader;
use App\Modules\Deposits\Infrastructure\Repositories\PlayerDepositReceiptReader;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedCreditReconciliation;
use App\Modules\FloatLedger\Infrastructure\Repositories\RoutedDepositDebitReader;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class PlayerDepositReceiptReaderTest extends TestCase
{
    #[DataProvider('changes')]
    public function test_player_receipt_requires_all_bound_owner_evidence(string $mutation, ?array $expected, string $originalAmount = '132.84'): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec("ATTACH DATABASE ':memory:' AS public");
        foreach (['offline-agent-financial.sql','offline-checkout.sql','offline-checkout-receipt.sql'] as $file) {
            $pdo->exec((string) file_get_contents(__DIR__.'/../Fixtures/'.$file));
        }
        if ($mutation !== '') {
            $pdo->exec($mutation);
        }
        $pdo->exec('PRAGMA query_only=ON');
        $db = new SQLiteConnection($pdo);
        $context = new TenantContext();
        $tenant = $context->bind(1);
        $snapshot = new TenantReadSnapshot($db, $context);
        $credits = new RoutedCreditReconciliation($snapshot,new TenantProviderJournalReader($db,$context),new RoutedDepositDebitReader($context));
        $reader = new PlayerDepositReceiptReader($snapshot,$credits,static fn ($primary,$bound,$id) => $id === 17 ? 'BANK_TRANSFER' : null,
            (new ReceiptCustomizationReader($snapshot))->matches(...));
        $intent = new FinancialProviderIntent($tenant,3,FinancialAdapterMethod::Credit,'DP-EXAMPLE-A','expected-receipt-key','expected-receipt-payload');
        $at = new DateTimeImmutable('2026-12-01T00:00:00Z');
        $requested = Money::fromWire(['amount'=>$originalAmount,'currency'=>'ETB']);
        $credited = Money::fromWire(['amount'=>'125.31','currency'=>'ETB']);
        $read = fn (int $session, int $player) => $snapshot->run(fn () => $reader->forSession(
            $db,$tenant,$session,70,$player,$requested,$credited,22,$intent,$at));
        self::assertSame($expected,$read(101,5));
        self::assertNull($read(201,5));
        self::assertNull($read(101,9));
    }

    public static function changes(): iterable
    {
        yield 'customized receipt' => ['', ['credited'=>'125.31','method'=>'BANK_TRANSFER']];
        yield 'successful attempt at finalization' => [
            "UPDATE public.provider_operations SET last_attempt_at='2026-11-30T23:57:50.000000Z' WHERE id=22",
            ['credited'=>'125.31','method'=>'BANK_TRANSFER']];
        yield 'unchanged receipt with its NONE metadata' => [
            "UPDATE public.deposit_requests SET requested_amount='125.31', customization_type='NONE' WHERE id=70;
             UPDATE public.deposit_payment_account_snapshots SET amount_displayed='125.31';
             UPDATE public.deposit_customization_metadata SET requested_amount='125.31', customization_type='NONE'",
            ['credited'=>'125.31','method'=>'BANK_TRANSFER'], '125.31'];
        yield 'unchanged receipt missing its metadata' => [
            "UPDATE public.deposit_requests SET requested_amount='125.31', customization_type='NONE' WHERE id=70;
             UPDATE public.deposit_payment_account_snapshots SET amount_displayed='125.31';
             DELETE FROM public.deposit_customization_metadata",null,'125.31'];
        yield 'upward receipt' => [
            "UPDATE public.deposit_requests SET requested_amount='120.00', customization_type='UPWARD' WHERE id=70;
             UPDATE public.deposit_payment_account_snapshots SET amount_displayed='120.00';
             UPDATE public.deposit_customization_metadata SET requested_amount='120.00', customization_type='UPWARD'",
            ['credited'=>'125.31','method'=>'BANK_TRANSFER'], '120.00'];
        foreach ([
            'successful attempt after posting' => "UPDATE public.provider_operations SET last_attempt_at='2026-11-30T23:57:50.000001Z' WHERE id=22",
            'successful attempt in the future' => "UPDATE public.provider_operations SET last_attempt_at='2026-12-03T00:00:00Z' WHERE id=22",
            'consumer journal ambiguity' => "UPDATE public.provider_operations SET status='AMBIGUOUS'",
            'provider ref' => "UPDATE public.deposit_requests SET provider_finality_ref='else'",
            'other method' => 'UPDATE public.deposit_requests SET payment_method_id=18',
            'wrong displayed method' => 'UPDATE public.deposit_payment_account_snapshots SET payment_method_id=11',
            'displayed amount differs from request' => "UPDATE public.deposit_payment_account_snapshots SET amount_displayed='999.99'",
            'cross-tenant instruction snapshot' => 'UPDATE public.deposit_payment_account_snapshots SET tenant_id=9',
            'snapshot after posting' => "UPDATE public.deposit_payment_account_snapshots SET snapshotted_at='2026-12-01T01:00:00Z'",
            'unproven customization' => 'DELETE FROM public.deposit_customization_metadata',
            'duplicate customization' => 'INSERT INTO public.deposit_customization_metadata SELECT * FROM public.deposit_customization_metadata',
            'wrong assignment owner' => 'UPDATE public.deposit_customization_metadata SET agent_id=92',
            'foreign customization' => 'UPDATE public.deposit_customization_metadata SET tenant_id=9',
            'customization amount' => "UPDATE public.deposit_customization_metadata SET confirmed_amount='125.30'",
            'inverted adjustment' => "UPDATE public.deposit_requests SET customization_type='UPWARD'",
            'different confirmed amount' => "UPDATE public.deposit_requests SET confirmed_amount='120.00'",
            'requested amount changed' => "UPDATE public.deposit_requests SET requested_amount='99.00'",
            'missing debit' => "DELETE FROM public.agent_float_ledger_entries WHERE entry_type='DEPOSIT_DEBIT'",
            'ledger timestamp' => "UPDATE public.agent_float_ledger_entries SET created_at='2026-11-30T23:57:51Z'",
            'hold link' => "UPDATE public.float_holds SET converted_ledger_entry_id=44 WHERE source_type='DEPOSIT'",
            'result after observation' => "UPDATE public.deposit_requests SET updated_at='2026-12-01T00:00:01Z'",
            'prior reversal' => "UPDATE public.deposit_requests SET provider_reversal_status='REPORTED'",
            'request no longer terminal' => "UPDATE public.deposit_requests SET status='RECOVERY_PENDING'",
            'mismatched original intent' => "UPDATE public.provider_operations SET payload_hash='modified'",
        ] as $name => $mutation) {
            yield $name => [$mutation,null];
        }
    }
}
