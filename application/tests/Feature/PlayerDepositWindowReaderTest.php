<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Audit\Infrastructure\Repositories\RecordedPaymentEventReader;
use App\Modules\Deposits\Infrastructure\Repositories\DepositCheckoutReader;
use App\Modules\Deposits\Infrastructure\Repositories\PlayerDepositWindowReader;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedDepositTimelineReader;
use App\Modules\Iframe\Infrastructure\Repositories\CheckoutStatusReader;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCheckoutReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class PlayerDepositWindowReaderTest extends TestCase
{
    #[DataProvider('scenarios')]
    public function test_observe_from_the_bound_consumed_session(string $state, string $change, ?string $expected): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec("ATTACH DATABASE ':memory:' AS public");
        $fixtures = __DIR__.'/../Fixtures/';
        foreach (['offline-agent-financial','offline-checkout','offline-checkout-window'] as $name) {
            $pdo->exec((string) file_get_contents($fixtures.$name.'.sql'));
        }
        if ($state !== 'submitted') {
            $pdo->exec((string) file_get_contents($fixtures.'offline-checkout-window-'.$state.'.sql'));
        }
        $pdo->exec("INSERT INTO public.checkout_sessions VALUES(101,1,3,5,'DEPOSIT','CONSUMED','ETB',
            '2026-11-30T23:45:00Z','2026-12-01T00:05:00Z','bound-session')");
        if ($change !== '') {
            $pdo->exec($change);
        }
        $pdo->exec('PRAGMA query_only=ON');
        $db = new SQLiteConnection($pdo);
        $context = new TenantContext();
        $context->bind(1);
        $snapshot = new TenantReadSnapshot($db,$context);
        $windows = new PlayerDepositWindowReader($snapshot,new RoutedDepositTimelineReader($snapshot,new RecordedPaymentEventReader($context)),
            require $fixtures.'offline-checkout-window.php',require $fixtures.'offline-checkout-window-funds.php');
        $reader = new CheckoutStatusReader($snapshot,(new DepositCheckoutReader($context))->forSession(...),
            (new WithdrawalCheckoutReader($context))->forSession(...),null,$windows->forSession(...));
        $result = $reader->observe(101,'bound-session',new DateTimeImmutable('2026-12-01T00:00:00Z'));
        if ($expected === null) {
            self::assertNull($result);
            return;
        }
        $detail = $expected === 'submitted' ? ['submittedAt'=>'2026-11-30T23:55:00.000000Z'] : ['publicReference'=>'DP-01M2QJ2WP00000000000000009'];
        self::assertSame(['direction'=>'DEPOSIT','requested'=>'132.84','currency'=>'ETB','status'=>$expected,...$detail],$result);
    }

    public static function scenarios(): iterable
    {
        yield 'submitted after the payment window elapsed' => ['submitted','','submitted'];
        yield 'genuine expiry at the inclusive boundary' => ['expired','','paymentWindowExpired'];
        yield 'agent marked payment not found' => ['not-found','','paymentNotFound'];
        yield 'foreign overlapping satellites do not affect local facts' => ['submitted',
            "INSERT INTO public.external_transaction_refs VALUES(21,2,'DEPOSIT_SUBMISSION',70,'TERMINAL_FAILED');
             INSERT INTO public.transaction_state_events SELECT id,2,resource_type,resource_id,from_status,to_status,assignment_version,occurred_at,cause,actor_id
             FROM public.transaction_state_events WHERE tenant_id=1", 'submitted'];
        foreach ([
            'missing submission'=>['submitted','DELETE FROM public.deposit_payment_submissions'],
            'duplicate submission'=>['submitted','INSERT INTO public.deposit_payment_submissions SELECT * FROM public.deposit_payment_submissions'],
            'foreign submission'=>['submitted','UPDATE public.deposit_payment_submissions SET tenant_id=2'],
            'duplicate registry link'=>['submitted',"INSERT INTO public.external_transaction_refs VALUES(22,1,'DEPOSIT_SUBMISSION',70,'ACTIVE')"],
            'wrong outcome'=>['not-found',"UPDATE public.external_transaction_refs SET outcome='ACTIVE'"],
            'wrong usage'=>['submitted',"UPDATE public.external_transaction_refs SET usage_type='MANUAL_DEPOSIT'"],
            'submission tied to expiry'=>['submitted',"UPDATE public.deposit_requests SET expiry_at='2026-11-30T23:55:00Z' WHERE id=70 AND tenant_id=1"],
            'submission cannot auto-expire'=>['expired',"INSERT INTO public.deposit_payment_submissions VALUES(1,70,'2026-11-30T23:55:00Z',21)"],
            'dangling claim after expiry'=>['expired',"INSERT INTO public.external_transaction_refs VALUES(21,1,'DEPOSIT_SUBMISSION',70,'ACTIVE')"],
            'future recorded event'=>['not-found',"UPDATE public.transaction_state_events SET occurred_at='2026-12-01T00:00:01Z' WHERE id=5"],
            'no state event'=>['expired','DELETE FROM public.transaction_state_events WHERE id=4'],
            'out of order event'=>['submitted',"UPDATE public.transaction_state_events SET from_status='EXPIRED' WHERE id=4"],
            'creation by a different player'=>['submitted','UPDATE public.transaction_state_events SET actor_id=8 WHERE id=1'],
            'creation without player cause'=>['expired',"UPDATE public.transaction_state_events SET cause='SYSTEM' WHERE id=1"],
            'assigned through staff'=>['not-found',"UPDATE public.transaction_state_events SET cause='STAFF' WHERE id=2"],
            'instructions routed by an individual'=>['expired','UPDATE public.transaction_state_events SET actor_id=4 WHERE id=3'],
            'wrong event actor'=>['not-found','UPDATE public.transaction_state_events SET actor_id=7 WHERE id=5'],
            'unverified on behalf action'=>['not-found',"UPDATE public.transaction_state_events SET cause='STAFF' WHERE id=5"],
            'wrong submitter'=>['submitted','UPDATE public.transaction_state_events SET actor_id=81 WHERE id=4'],
            'expiry attributed to a person'=>['expired','UPDATE public.transaction_state_events SET actor_id=8 WHERE id=4'],
            'foreign account assignment'=>['submitted','UPDATE public.deposit_assignments SET tenant_id=2 WHERE deposit_id=70'],
            'absent instruction snapshot'=>['expired','DELETE FROM public.deposit_payment_account_snapshots'],
            'different amount shown'=>['submitted',"UPDATE public.deposit_payment_account_snapshots SET amount_displayed='132.83'"],
            'private identifier masquerades as public'=>['expired',"UPDATE public.deposit_requests SET reference='private-ref' WHERE id=70"],
            'financial posting contradicts closed window'=>['not-found',"UPDATE public.deposit_requests SET confirmed_amount='132.84' WHERE id=70"],
            'posted ledger entry'=>['expired',"UPDATE public.agent_float_ledger_entries SET transaction_reference='DP-01M2QJ2WP00000000000000009' WHERE id=11"],
            'provider attempt'=>['submitted',"UPDATE public.provider_operations SET transaction_ref='DP-01M2QJ2WP00000000000000009' WHERE tenant_id=1"],
            'hold contradicts PNF'=>['not-found',"INSERT INTO public.float_holds VALUES(1,44,10,'DEPOSIT',70,'132.84','ACTIVE',NULL)"],
            'unreleased obligation'=>['expired',"UPDATE public.routing_exposures SET status='ACTIVE' WHERE deposit_id=70"],
            'other account'=>['submitted','UPDATE public.routing_exposures SET float_account_id=20 WHERE deposit_id=70'],
            'different original subject'=>['not-found','UPDATE public.checkout_sessions SET player_ref_id=9'],
        ] as $name => [$state,$sql]) {
            yield $name => [$state,$sql,null];
        }
    }
}
