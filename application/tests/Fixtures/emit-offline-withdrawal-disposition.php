<?php

declare(strict_types=1);

use App\Kernel\Tenancy\TenantId;
use App\Modules\Deposits\Infrastructure\Repositories\DepositCheckoutReader;
use App\Modules\Iframe\Infrastructure\Repositories\CheckoutStatusReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\PlayerCancellationCategoryReader;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDisposition;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCheckoutReader;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalPlayerOutcomeReader;
use Illuminate\Database\Connection;
use Tests\Fixtures\Withdrawal\OfflineWithdrawalDisposition;

return static function (string $tenant, string $surface, string $scenario): ?array {
    if ($tenant !== 'east') {
        return null;
    }
    $source = new OfflineWithdrawalDisposition($scenario === 'cancelled-destination' ? 'cancelled-agent' : $scenario);
    $db = $source->db;
    if ($scenario === 'cancelled-destination') {
        $db->store("UPDATE public.withdrawal_reason_snapshots SET code='INVALID_ACCOUNT_NUMBER',category='PLAYER_DETAILS' WHERE tenant_id=7 AND id=71");
    }
    $db->pdo->exec(<<<'SQL'
        PRAGMA query_only=OFF;
        CREATE TABLE public.tenants (id INTEGER, public_ref TEXT);
        CREATE TABLE public.agents (tenant_id INTEGER,id INTEGER,public_ref TEXT,status TEXT);
        INSERT INTO public.tenants VALUES (7,'DEMO-WITHDRAWAL-007'),(8,'DEMO-WITHDRAWAL-008');
        INSERT INTO public.agents VALUES (7,21,'AG-WITHDRAWAL-021','ACTIVE'),(8,21,'AG-OTHER-021','ACTIVE');
        CREATE TABLE public.checkout_sessions (id INTEGER, tenant_id INTEGER, integration_id INTEGER, player_ref_id INTEGER,
            direction TEXT, status TEXT, currency TEXT, created_at TEXT, expires_at TEXT, session_token_hash TEXT);
        CREATE TABLE public.deposit_requests (id INTEGER,tenant_id INTEGER,checkout_session_id INTEGER, integration_id INTEGER,
            player_ref_id INTEGER,currency TEXT,status TEXT,requested_amount TEXT,created_at TEXT,updated_at TEXT);
        PRAGMA query_only=ON;
        SQL);
    $session = 'local-east-'.$surface.'-'.$scenario;
    $hash = hash('sha256','fixture-consumed/'.$session);
    $db->store("INSERT INTO public.checkout_sessions VALUES (55,7,3,57,'WITHDRAWAL','CONSUMED','ETB','2026-09-01T11:55:00Z','2026-09-01T12:15:00Z',?)",[$hash]);
    $asOf = '2026-09-01T12:08:00Z';
    $cutoff = new DateTimeImmutable($asOf);
    if ($surface === 'player-withdrawal') {
        $outcomes = new WithdrawalPlayerOutcomeReader($db->snapshot,$source->reader,
            (new PlayerCancellationCategoryReader($db->snapshot))->forAssignment(...));
        $project = fn ($primary,$binding,$id,$row,$at) => $outcomes->forSession($primary,$binding,$id,$row,$source->amount,$source->journalId,$source->intent,$at);
        $reader = new CheckoutStatusReader($db->snapshot,(new DepositCheckoutReader($db->context))->forSession(...),
            (new WithdrawalCheckoutReader($db->context))->forSession(...),withdrawalOutcome:$project);
        $data = $reader->observe(55,$hash,$cutoff);
        return $data === null ? null : ['source'=>'offline-checkout-v1','realm'=>'player',
            'scope'=>['tenant'=>'DEMO-WITHDRAWAL-007','session'=>$session,'direction'=>'WITHDRAWAL','revision'=>1,'asOf'=>$asOf],
            ...array_intersect_key($data,array_flip(['status','requested','currency','category','destinationSuffix']))];
    }
    return $db->snapshot->run(function (Connection $primary,TenantId $binding) use ($source,$asOf,$cutoff,$session,$surface): ?array {
        $rows = $primary->select('SELECT t.public_ref AS tenant, a.public_ref AS agent, a.status FROM public.tenants t
            JOIN public.agents a ON a.tenant_id=t.id WHERE t.id=? AND a.id=? LIMIT 2',[$binding->value,21],false);
        if (count($rows) !== 1 || $rows[0]->status !== 'ACTIVE') {
            return null;
        }
        $disposition = $source->reader->inspectOnPrimary($primary,$binding,41,57,$source->amount,$source->journalId,$source->intent,$cutoff,agentId:21);
        $status = match ($disposition) {
            WithdrawalDisposition::ConfirmedCredit => 'paid',
            WithdrawalDisposition::CancelledWithAgentAttestation => 'cancelledWithAttestation',
            WithdrawalDisposition::PayoutClaimRecorded => 'claimRecorded',
            default => null,
        };
        if ($status === null) {
            return null;
        }
        $realm = $surface === 'self' ? 'agent' : 'tenant';
        return ['source'=>'offline-assigned-withdrawal-v1','realm'=>$realm,
            'scope'=>['tenant'=>$rows[0]->tenant,'agent'=>$rows[0]->agent,'session'=>$session,'revision'=>1,'asOf'=>$asOf,
                ...($realm === 'tenant' ? ['staff'=>'local-withdrawal-reviewer'] : [])],
            'reference'=>OfflineWithdrawalDisposition::REFERENCE,'amount'=>$source->amount->toString(),'currency'=>'ETB','status'=>$status];
    });
};
