<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Deposits\Infrastructure\Repositories\DepositCheckoutReader;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCheckoutReader;
use App\Modules\Iframe\Infrastructure\Repositories\CheckoutStatusReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class CheckoutStatusReaderTest extends TestCase
{
    #[DataProvider('observations')]
    public function test_status_is_private_to_a_consumed_live_session_with_one_consistent_transaction(
        string $change, ?string $publicStatus,
    ): void {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec("ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.deposit_requests(tenant_id INTEGER,id INTEGER,reference TEXT,requested_amount TEXT,currency TEXT,status TEXT);");
        $pdo->exec((string) file_get_contents(__DIR__.'/../Fixtures/offline-checkout.sql'));
        $pdo->exec("INSERT INTO public.checkout_sessions VALUES
            (101,1,3,5,'DEPOSIT','CONSUMED','ETB','2026-11-30T23:45:00Z','2026-12-01T00:05:00Z','example');");
        if ($change !== '') {
            $pdo->exec($change);
        }
        $pdo->exec('PRAGMA query_only=ON');
        $context = new TenantContext();
        $context->bind(1);
        $reader = new CheckoutStatusReader(new TenantReadSnapshot(new SQLiteConnection($pdo), $context),
            (new DepositCheckoutReader($context))->forSession(...), (new WithdrawalCheckoutReader($context))->forSession(...));
        $result = $reader->observe(101, 'example', new DateTimeImmutable('2026-12-01T00:00:00Z'));
        self::assertSame($publicStatus === null ? null : ['direction' => 'DEPOSIT', 'status' => $publicStatus,
            'requested' => '132.84', 'currency' => 'ETB'], $result);
        self::assertNull($reader->observe(101, 'wrong', new DateTimeImmutable('2026-12-01T00:00:00Z')));
        self::assertNull($reader->observe(201, 'example', new DateTimeImmutable('2026-12-01T00:00:00Z')));
    }

    /** @return array<string, array{string, ?string}> */
    public static function observations(): array
    {
        $s = 'UPDATE public.checkout_sessions SET ';
        $d = 'UPDATE public.deposit_requests SET ';
        return [
            'recovery is confirming' => ['', 'confirming'],
            'credit pending has same public status' => [$d."status='PROVIDER_CREDIT_PENDING'", 'confirming'],
            'unknown instruction contents' => [$d."status='AWAITING_PAYMENT'", 'instructionsUnavailable'],
            'only consumed session status read' => [$s."status='ACTIVE'", null],
            'revoked' => [$s."status='REVOKED'", null],
            'expiry inclusive' => [$s."expires_at='2026-12-01T00:00:00Z'", null],
            'future session' => [$s."created_at='2026-12-01T00:00:01Z'", null],
            'malformed expiry' => [$s."expires_at='later'", null],
            'stale tenant binding' => [$s.'tenant_id=2', null],
            'foreign transaction tenant' => [$d.'tenant_id=2', null],
            'foreign player' => [$d.'player_ref_id=6', null],
            'missing owner' => [$d.'player_ref_id=NULL', null],
            'foreign integration' => [$d.'integration_id=4', null],
            'other direction' => [$s."direction='WITHDRAWAL'", null],
            'future transaction observation' => [$d."updated_at='2026-12-01T00:00:01Z'", null],
            'transaction before session' => [$d."created_at='2026-11-30T21:45:00Z'", null],
            'invalid amount' => [$d."requested_amount='1.001'", null],
            'zero amount' => [$d."requested_amount='0.00'", null],
            'different currency' => [$d."currency='USD'", null],
            'unknown state' => [$d."status='PAID'", null],
            'unjoined terminal receipt' => [$d."status='CONFIRMED'", null],
            'two deposits' => ["INSERT INTO public.deposit_requests SELECT * FROM public.deposit_requests WHERE checkout_session_id=101", null],
            'both directions' => ['UPDATE public.withdrawal_requests SET checkout_session_id=101', null],
            'foreign session id and opposite-direction rows do not shadow own transaction' => [
                "INSERT INTO public.checkout_sessions SELECT id,2,integration_id,player_ref_id,direction,status,currency,created_at,expires_at,session_token_hash FROM public.checkout_sessions;
                 UPDATE public.withdrawal_requests SET checkout_session_id=101 WHERE tenant_id=2", 'confirming'],
            'foreign deposit does not shadow own transaction' => [
                'UPDATE public.deposit_requests SET checkout_session_id=101 WHERE tenant_id=2', 'confirming'],
            'two matching sessions' => ['INSERT INTO public.checkout_sessions SELECT * FROM public.checkout_sessions', null],
        ];
    }
}
