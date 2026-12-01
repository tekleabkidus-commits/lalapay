<?php

declare(strict_types=1);

namespace Tests\Fixtures\Withdrawal;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Audit\Infrastructure\Repositories\RecordedPaymentEventReader;
use App\Modules\FloatLedger\Infrastructure\Repositories\WithdrawalCreditEffectReader;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as Method;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use App\Modules\WithdrawalReasons\Infrastructure\Repositories\RecordedWithdrawalReasons;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDisposition;
use App\Modules\Withdrawals\Domain\ValueObjects\WithdrawalPriorConfirmation;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalCreditReconciliation;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalDispositionReconciliation;
use App\Modules\Withdrawals\Infrastructure\Repositories\WithdrawalTimelineReader;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

/** Isolated persisted histories. Synthetic registry adapter pending adoption of the production owner boundary. */
final readonly class OfflineWithdrawalDisposition
{
    public const REFERENCE = 'WD-01K52000000000000000000001';
    public OfflineProviderDatabase $db;
    public WithdrawalDispositionReconciliation $reader;
    public FinancialProviderIntent $intent;
    public int $journalId;
    public Money $amount;
    public ?WithdrawalPriorConfirmation $prior;

    public function __construct(string $scenario = 'paid')
    {
        $this->db = new OfflineProviderDatabase();
        $waiting = $scenario === 'held';
        $this->journalId = $waiting ? 11 : 12;
        $this->amount = Money::of('10.01',Currency::ETB);
        $statuses = match ($scenario) {
            'held' => [],
            'paid' => ['PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING','CONFIRMED'],
            'claimed' => ['PAYOUT_CLAIMED'],
            'recovery' => ['PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING','RECOVERY_PENDING'],
            'exception','exception-restoration','exception-release-failed' => ['PAYOUT_CLAIMED','PROVIDER_CONFIRM_PENDING','EXCEPTION_REVIEW'],
            'live-unpaid','lapsed-unpaid' => ['PAYOUT_CLAIMED','EXCEPTION_REVIEW','EXCEPTION_RESOLVED_UNPAID'],
            'cancelled-agent','cancelled-player','cancelled-unassigned-player','refunded-agent' => ['CANCEL_PENDING','PROVIDER_RELEASE_PENDING','CANCELLED'],
            'restoration' => ['CANCEL_PENDING','PROVIDER_RELEASE_PENDING'],
            default => throw new InvalidArgumentException('Unknown offline withdrawal scenario.'),
        };
        $cancel = ($statuses[0] ?? null) === 'CANCEL_PENDING';
        $unassigned = $waiting || $scenario === 'cancelled-unassigned-player';
        $isPlayer = $scenario === 'cancelled-player' || $unassigned;
        $liveException = in_array($scenario,['live-unpaid','exception-restoration','exception-release-failed'],true);
        $method = !$cancel && !$liveException ? Method::Confirm : ($scenario === 'refunded-agent' ? Method::Refund : Method::Release);
        $this->intent = $waiting ? new FinancialProviderIntent($this->db->tenant,3,Method::Hold,self::REFERENCE,'hold-key','hold-payload')
            : new FinancialProviderIntent($this->db->tenant,3,$method,self::REFERENCE,'phase-a-key','pinned-payload');
        $this->prior = $liveException ? new WithdrawalPriorConfirmation(13,
            new FinancialProviderIntent($this->db->tenant,3,Method::Confirm,self::REFERENCE,'original-confirm','pinned-confirm')) : null;
        $this->install();
        $status = $waiting ? 'PLAYER_BALANCE_HELD' : end($statuses);
        $terminal = in_array($status,['CONFIRMED','CANCELLED','EXCEPTION_RESOLVED_UNPAID'],true);
        $success = in_array($status,['CONFIRMED','CANCELLED'],true);
        $exception = in_array($status,['EXCEPTION_REVIEW','EXCEPTION_RESOLVED_UNPAID'],true);
        $request = [7,41,55,57,3,self::REFERENCE,'10.01','ETB',4,$status,$unassigned ? 0 : 1,0,3,'hold-ref',
            $cancel || $waiting ? null : 81,$success ? 'final-ref' : null,$cancel && !$isPlayer ? 1 : null,
            $exception ? ($liveException ? 'LIVE_CONFIRM_REJECTED' : 'LAPSED_OR_NOT_FOUND') : null,$status === 'EXCEPTION_RESOLVED_UNPAID' ? 1 : 0,null,
            self::at(0),self::at(7),$terminal ? self::at(7) : null];
        $this->db->store('INSERT INTO public.withdrawal_requests VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',$request);
        if ($waiting) {
            $this->db->store('ALTER TABLE public.withdrawal_requests ADD COLUMN hold_expires_at TEXT');
            $this->db->store('UPDATE public.withdrawal_requests SET hold_expires_at=?,updated_at=? WHERE tenant_id=7 AND id=41',[self::at(15),self::at(2)]);
        }
        if (!$unassigned) {
            $this->db->store('INSERT INTO public.withdrawal_assignments VALUES (7,41,1,21,?,?,?)',
            [self::at(3),$cancel && ($terminal || $isPlayer) ? self::at($isPlayer ? 5 : 7) : null,
            $cancel && ($terminal || $isPlayer) ? ($isPlayer ? 'PLAYER_CANCELLED' : 'CANCELLED:71') : null]);
        }
        $this->db->store("INSERT INTO public.withdrawal_payout_destination_snapshots VALUES (7,41,4,'•••• 4321',?)",[self::at(0)]);
        $this->db->store("INSERT INTO public.provider_operations VALUES (11,7,3,'holdWithdrawal',?,'hold-key','hold-payload','SUCCESS','hold-ref',1,?,?)",
            [self::REFERENCE,self::at(2),self::at(1)]);
        $journalStatus = $status === 'PAYOUT_CLAIMED' ? 'PENDING' : ($success ? 'SUCCESS' : ($exception ? 'FAILED' : 'AMBIGUOUS'));
        if ($liveException) {
            $this->db->store("INSERT INTO public.provider_operations VALUES (13,7,3,'confirmWithdrawal',?,'original-confirm','pinned-confirm','FAILED',NULL,1,?,?)",
                [self::REFERENCE,self::at(6),self::at(5)]);
            $journalStatus = match ($scenario) { 'live-unpaid'=>'SUCCESS', 'exception-restoration'=>'AMBIGUOUS', default=>'FAILED' };
        }
        if (!$waiting) {
            $this->db->store('INSERT INTO public.provider_operations VALUES (12,7,3,?,?,?,?,?,?,?,?,?)',
                [$method->value,self::REFERENCE,'phase-a-key','pinned-payload',$journalStatus,$journalStatus === 'SUCCESS' ? 'final-ref' : null,
                $journalStatus === 'PENDING' ? 0 : 1,$journalStatus === 'PENDING' ? null : self::at($liveException ? 7 : 6),self::at($liveException ? 7 : 5)]);
        }
        if ($cancel) {
            $this->db->store('INSERT INTO public.withdrawal_reason_snapshots VALUES (71,7,41,?,?,1,?,?,?,?,?,?)',
                [$unassigned ? 0 : 1,$isPlayer ? 'PLAYER_CANCELLED_SYSTEM' : 'BANK_NOT_SUPPORTED',$isPlayer ? 'PLAYER_DETAILS' : 'PAYMENT_METHOD',
                'CANCEL','NONE',$isPlayer ? 'PLAYER' : 'AGENT',$isPlayer ? 57 : 21,$isPlayer ? null : 1]);
        } elseif (!$waiting) {
            $this->db->store("INSERT INTO public.external_transaction_refs VALUES (81,7,'WITHDRAWAL_PAYOUT',41,?,?,?)",
                [$status === 'CONFIRMED' ? 'SUCCESSFUL' : ($status === 'EXCEPTION_RESOLVED_UNPAID' ? 'TERMINAL_FAILED' : 'ACTIVE'),self::at(5),self::at($terminal ? 7 : 5)]);
        }
        $this->db->store("INSERT INTO public.agent_float_accounts VALUES (7,70,21,'ETB')");
        if ($status === 'CONFIRMED') {
            $this->db->store("INSERT INTO public.agent_float_ledger_entries VALUES (7,91,70,12,?,'WITHDRAWAL_CREDIT','10.01','ETB',NULL,NULL,?)",[self::REFERENCE,self::at(7)]);
        }
        $transitions = [['CREATED',0,'PLAYER',57],['HOLD_PENDING',1,'SYSTEM',null],['PLAYER_BALANCE_HELD',2,'PROVIDER',null],
        ];
        if (!$unassigned) {
            $transitions[] = ['AGENT_ASSIGNED',3,'SYSTEM',null];
        }
        if (!$isPlayer) {
            $transitions[] = ['PROCESSING',4,'AGENT_ACTION',21];
        }
        foreach ($statuses as $offset => $to) {
            $cause = $offset === 0 ? ($isPlayer ? 'PLAYER' : 'AGENT_ACTION') : ($to === 'EXCEPTION_RESOLVED_UNPAID' ? 'STAFF' : 'SYSTEM');
            $actor = match ($cause) { 'AGENT_ACTION'=>21,'PLAYER'=>57,'STAFF'=>33,default=>null };
            $transitions[] = [$to,5+$offset,$cause,$actor];
        }
        $from = null;
        foreach ($transitions as $i => [$to,$minute,$cause,$actor]) {
            $this->db->store("INSERT INTO public.transaction_state_events VALUES (?,7,'WITHDRAWAL',41,?,?,?,?,?,?)",
                [$i+1,$from,$to,$unassigned || $i<3 ? 0 : 1,self::at($minute),$cause,$actor]);
            $from = $to;
        }
        $reasons = new RecordedWithdrawalReasons($this->db->context);
        $timeline = new WithdrawalTimelineReader($this->db->snapshot,new RecordedPaymentEventReader($this->db->context),$reasons);
        $journal = new TenantProviderJournalReader($this->db->connection,$this->db->context);
        $funds = new WithdrawalCreditEffectReader($this->db->context);
        $credits = new WithdrawalCreditReconciliation($this->db->snapshot,$journal,$funds);
        $this->reader = new WithdrawalDispositionReconciliation($this->db->snapshot,$timeline,$credits,$journal,$funds,$reasons,self::registry(...));
    }

    public function assess(?int $sessionId = 55, ?int $agentId = null, ?DateTimeImmutable $asOf = null): WithdrawalDisposition
    {
        return $this->db->snapshot->run(fn (Connection $db,TenantId $tenant) => $this->reader->inspectOnPrimary(
            $db,$tenant,41,57,$this->amount,$this->journalId,$this->intent,$asOf ?? new DateTimeImmutable(self::at(8)),$sessionId,$agentId,$this->prior));
    }

    private static function registry(Connection $db,TenantId $tenant,int $id,?int $payoutId,string $expected,
        ?DateTimeImmutable $claimed,?DateTimeImmutable $terminal): bool
    {
        $rows = $db->select("SELECT id,source_id,usage_type,outcome,created_at,updated_at FROM public.external_transaction_refs
            WHERE tenant_id=? AND (id=? OR (source_id=? AND usage_type='WITHDRAWAL_PAYOUT')) LIMIT 2",[$tenant->value,$payoutId,$id],false);
        if ($payoutId === null) {
            return $expected === 'ABSENT' && $rows === [];
        }
        $r = count($rows) === 1 ? $rows[0] : null;
        return $r && (string)$r->id === (string)$payoutId && (string)$r->source_id === (string)$id && $r->usage_type === 'WITHDRAWAL_PAYOUT'
            && $r->outcome === $expected && $claimed !== null && StoredInstant::tryParse($r->created_at) == $claimed
            && StoredInstant::tryParse($r->updated_at) == ($terminal ?? $claimed);
    }

    private function install(): void
    {
        $this->db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            CREATE TABLE public.withdrawal_requests (tenant_id INTEGER,id INTEGER,checkout_session_id INTEGER,player_ref_id INTEGER,integration_id INTEGER,reference TEXT,
                amount TEXT,currency TEXT,payment_method_id INTEGER,status TEXT,assignment_version INTEGER,redirect_count INTEGER,max_reassignments INTEGER,provider_hold_ref TEXT,
                payout_external_ref_id INTEGER,provider_finality_ref TEXT,agent_confirmed_unpaid INTEGER,hold_disposition TEXT,resolved_by_staff INTEGER,frozen_at TEXT,
                created_at TEXT,updated_at TEXT,finalized_at TEXT);
            CREATE TABLE public.withdrawal_assignments (tenant_id INTEGER,withdrawal_id INTEGER,assignment_version INTEGER,agent_id INTEGER,assigned_at TEXT,revoked_at TEXT,revoke_cause TEXT);
            CREATE TABLE public.withdrawal_payout_destination_snapshots (tenant_id INTEGER,withdrawal_id INTEGER,payment_method_id INTEGER,destination_masked TEXT,snapshotted_at TEXT);
            CREATE TABLE public.withdrawal_reason_snapshots (id INTEGER,tenant_id INTEGER,withdrawal_id INTEGER,assignment_version INTEGER,code TEXT,version INTEGER,
                category TEXT,action TEXT,performance_impact TEXT,actor_type TEXT,actor_id INTEGER,agent_confirmed_unpaid INTEGER);
            CREATE TABLE public.external_transaction_refs (id INTEGER,tenant_id INTEGER,usage_type TEXT,source_id INTEGER,outcome TEXT,created_at TEXT,updated_at TEXT);
            CREATE TABLE public.agent_float_ledger_entries (tenant_id INTEGER,id INTEGER,float_account_id INTEGER,provider_operation_id INTEGER,transaction_reference TEXT,
                entry_type TEXT,amount TEXT,currency TEXT,reversal_of INTEGER,transfer_id INTEGER,created_at TEXT);
            CREATE TABLE public.agent_float_accounts (tenant_id INTEGER,id INTEGER,agent_id INTEGER,currency TEXT);
            CREATE TABLE public.transaction_state_events (id INTEGER,tenant_id INTEGER,resource_type TEXT,resource_id INTEGER,from_status TEXT,to_status TEXT,
                assignment_version INTEGER,occurred_at TEXT,cause TEXT,actor_id INTEGER);
            PRAGMA query_only=ON;
            SQL);
    }

    private static function at(int $minute): string
    {
        return sprintf('2026-09-01T12:%02d:00Z',$minute);
    }
}
