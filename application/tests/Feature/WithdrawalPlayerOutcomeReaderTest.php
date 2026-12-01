<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\PlayerCancellationCategoryReader;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCheckoutReader;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalPlayerOutcomeReader;
use DateTimeImmutable;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Withdrawal\OfflineWithdrawalDisposition;

final class WithdrawalPlayerOutcomeReaderTest extends TestCase
{
    #[DataProvider('observations')]
    public function test_only_corroborated_and_player_safe_facts_are_shown(string $scenario,string $change,?array $expected): void
    {
        $fixture = new OfflineWithdrawalDisposition($scenario);
        $db = $fixture->db;
        if ($change !== '') {
            $db->store($change);
        }
        $reader = new WithdrawalPlayerOutcomeReader($db->snapshot,$fixture->reader,(new PlayerCancellationCategoryReader($db->snapshot))->forAssignment(...));
        $db->snapshot->run(function () use($db,$fixture,$reader,$expected): void {
            $row = (new WithdrawalCheckoutReader($db->context))->forSession($db->connection,$db->tenant,55)[0];
            $at = new DateTimeImmutable('2026-09-01T12:08:00Z');
            $read = fn ($id,$amount) => $reader->forSession($db->connection,$db->tenant,$id,$row,$amount,$fixture->journalId,$fixture->intent,$at);
            self::assertSame($expected,$read(55,$fixture->amount));
            self::assertNull($read(56,$fixture->amount));
            self::assertNull($read(55,Money::of('10.02',Currency::ETB)));
        });
    }

    public static function observations(): iterable
    {
        yield ['held','',['status'=>'findingAgent']];
        yield ['held','UPDATE public.withdrawal_requests SET hold_expires_at=NULL',['status'=>'findingAgent']];
        foreach ([
            'hold expires at observation'=>"UPDATE public.withdrawal_requests SET hold_expires_at='2026-09-01T12:08:00Z'",
            'malformed horizon'=>"UPDATE public.withdrawal_requests SET hold_expires_at='never'",
            'hold attempt after held event'=>"UPDATE public.provider_operations SET last_attempt_at='2026-09-01T12:02:00.000001Z'",
            'hold journal after pending'=>"UPDATE public.provider_operations SET created_at='2026-09-01T12:01:00.000001Z'",
            'holder mismatch'=>"UPDATE public.withdrawal_requests SET provider_hold_ref='unrelated'",
            'wrong hold intent'=>"UPDATE public.provider_operations SET payload_hash='some-other-intent'",
            'unexpected journal'=>"INSERT INTO public.provider_operations SELECT 93,tenant_id,integration_id,'releaseWithdrawal',transaction_ref,'other',payload_hash,
                status,provider_ref,attempt_count,last_attempt_at,created_at FROM public.provider_operations WHERE id=11",
            'premature payout registry'=>"INSERT INTO public.external_transaction_refs VALUES (99,7,'WITHDRAWAL_PAYOUT',41,'ACTIVE','2026-09-01T12:02:00Z','2026-09-01T12:02:00Z')",
            'premature staff resolution'=>'UPDATE public.withdrawal_requests SET resolved_by_staff=1',
            'contradictory posting'=>"INSERT INTO public.agent_float_ledger_entries VALUES (7,91,70,11,'other','WITHDRAWAL_CREDIT','10.01','ETB',NULL,NULL,'2026-09-01T12:02:00Z')",
            'contradictory assignment'=>"INSERT INTO public.withdrawal_assignments VALUES (7,41,1,21,'2026-09-01T12:03:00Z',NULL,NULL)",
            'wrong player event'=>"UPDATE public.transaction_state_events SET actor_id=86 WHERE to_status='CREATED'",
        ] as $name=>$sql) {
            yield $name=>['held',$sql,null];
        }
        yield ['paid','',['status'=>'withdrawalPaid','destinationSuffix'=>'4321']];
        yield ['cancelled-player','',['status'=>'withdrawalCancelled','category'=>'playerCancelled']];
        yield ['cancelled-agent','',['status'=>'withdrawalCancelled','category'=>'generic']];
        yield ['refunded-agent','',['status'=>'withdrawalCancelled','category'=>'generic']];
        yield ['restoration','',['status'=>'withdrawalCancellationPending']];
        yield ['claimed','',['status'=>'processing']];
        yield ['recovery','',['status'=>'processing']];
        yield ['exception','',null];
        yield ['lapsed-unpaid','',null];
        foreach ([
            'unmasked destination' => "UPDATE public.withdrawal_payout_destination_snapshots SET destination_masked='01234567894321'",
            'foreign echo' => 'UPDATE public.withdrawal_payout_destination_snapshots SET tenant_id=8',
            'wrong method' => 'UPDATE public.withdrawal_payout_destination_snapshots SET payment_method_id=93',
            'late echo' => "UPDATE public.withdrawal_payout_destination_snapshots SET snapshotted_at='2026-09-01T12:07:00Z'",
            'duplicate echo' => 'INSERT INTO public.withdrawal_payout_destination_snapshots SELECT * FROM public.withdrawal_payout_destination_snapshots',
            'mismatched journal' => "UPDATE public.provider_operations SET payload_hash='other' WHERE id=12",
        ] as $name=>$sql) {
            yield $name => ['paid',$sql,null];
        }
        foreach ([
            'no reason row'=>'DELETE FROM public.withdrawal_reason_snapshots',
            'missing category'=>"UPDATE public.withdrawal_reason_snapshots SET category=''",
            'wrong protected category'=>"UPDATE public.withdrawal_reason_snapshots SET code='INVALID_ACCOUNT_NUMBER',category='SYSTEM'",
            'invalid player claim'=>"UPDATE public.withdrawal_reason_snapshots SET code='PLAYER_CANCELLED_SYSTEM',category='PLAYER_DETAILS'",
            'opposite action'=>"UPDATE public.withdrawal_reason_snapshots SET action='REDIRECT'",
            'false unpaid attestation'=>'UPDATE public.withdrawal_reason_snapshots SET agent_confirmed_unpaid=0',
            'duplicate reason'=>'INSERT INTO public.withdrawal_reason_snapshots SELECT * FROM public.withdrawal_reason_snapshots',
        ] as $name=>$sql) {
            yield $name => ['cancelled-agent',$sql,null];
        }
    }
}
