<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\Authorization\Infrastructure\Repositories\DatabaseTransferApprovalReader;
use App\Modules\FloatLedger\Infrastructure\Repositories\DatabaseTransferLedgerReader;
use App\Modules\FloatTransfers\Domain\ValueObjects\TransferPairStatus as Status;
use App\Modules\FloatTransfers\Infrastructure\Repositories\TransferPairIntegrityRepository;
use Illuminate\Database\QueryException;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class TransferPairIntegrityTest extends TestCase
{
    private const REF = 'FT-01M2QJ2WP00000000000000001';
    private const CORRECTION = 'FT-01M2QJ2WP00000000000000002';
    private const AMOUNT = '900719925474099.99';

    private PDO $pdo;
    private TenantContext $context;
    private TransferPairIntegrityRepository $repository;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.float_transfers(
                tenant_id INTEGER, id INTEGER, reference TEXT, kind TEXT, status TEXT, source_agent_id INTEGER,
                source_account_id INTEGER, destination_agent_id INTEGER, destination_account_id INTEGER,
                amount TEXT, currency TEXT, out_entry_id INTEGER, in_entry_id INTEGER, confirmed_at TEXT, completed_at TEXT,
                correction_of_transfer_id INTEGER, dual_approval_request_id INTEGER, payload_hash TEXT,
                created_by_actor_type TEXT, actor_agent_id INTEGER, actor_staff_id INTEGER, reason TEXT, evidence_refs TEXT
            );
            CREATE TABLE public.agent_float_accounts(tenant_id INTEGER,id INTEGER,agent_id INTEGER,currency TEXT);
            CREATE TABLE public.agent_float_ledger_entries(
                tenant_id INTEGER,id INTEGER,float_account_id INTEGER,entry_type TEXT,transfer_id INTEGER,amount TEXT,
                currency TEXT,operation_reference TEXT,transaction_reference TEXT,provider_operation_id INTEGER,reversal_of INTEGER,created_at TEXT
            );
            CREATE TABLE public.dual_approval_requests(
                tenant_id INTEGER,id INTEGER,action_type TEXT,resource_type TEXT,resource_id INTEGER,payload_hash TEXT,
                initiated_by INTEGER,approved_by INTEGER,status TEXT,created_at TEXT,decided_at TEXT,executed_at TEXT
            );
            SQL);
        $this->context = new TenantContext();
        $this->context->bind(1);
        $connection = new SQLiteConnection($this->pdo);
        $this->repository = new TransferPairIntegrityRepository(
            new TenantReadSnapshot($connection, $this->context),
            new DatabaseTransferLedgerReader($this->context),
            new DatabaseTransferApprovalReader($this->context),
            'float_transfer',
        );
    }

    private function insert(string $table, array $values): void
    {
        $marks = implode(',', array_fill(0, count($values), '?'));
        $this->pdo->prepare("INSERT INTO public.$table VALUES ($marks)")->execute($values);
    }

    private function base(): void
    {
        $this->insert('agent_float_accounts', [1,10,100,'ETB']);
        $this->insert('agent_float_accounts', [1,20,200,'ETB']);
        $this->insert('float_transfers', [1,1,self::REF,'PARENT_TO_CHILD','POSTED',100,10,200,20,self::AMOUNT,'ETB',11,12,
            '2026-01-01T00:00:00.000001Z','2026-01-01T00:00:00.000001Z',null,null,str_repeat('a',64),'AGENT',100,null,null,'[]']);
        $this->leg(11,1,10,false,self::REF);
        $this->leg(12,1,20,true,self::REF);
    }

    private function leg(int $id, int $transfer, int $account, bool $incoming, string $ref): void
    {
        $this->insert('agent_float_ledger_entries', [1,$id,$account,$incoming ? 'TRANSFER_IN':'TRANSFER_OUT',$transfer,
            ($incoming ? '':'-').self::AMOUNT,'ETB',$ref.($incoming ? '-IN':'-OUT'),null,null,null,
            $ref === self::CORRECTION ? '2026-01-02T00:00:00Z' : '2026-01-01T00:00:00.000001Z']);
    }

    private function correction(string $state = 'POSTED'): void
    {
        $approval = match ($state) {
            'POSTED' => 'EXECUTED', 'APPROVAL_PENDING' => 'PENDING', 'APPROVED' => 'APPROVED',
            'REJECTED','WITHDRAWN','SUPERSEDED' => 'REJECTED', default => null,
        };
        $posted = $state === 'POSTED';
        $this->insert('float_transfers', [1,2,self::CORRECTION,'CORRECTION',$state,200,20,100,10,self::AMOUNT,'ETB',
            $posted ? 21:null,$posted ? 22:null,$posted ? '2026-01-02T00:00:00Z':null,$posted ? '2026-01-02T00:00:00Z':null,1,
            $approval===null ? null:15,str_repeat('b',64),'TENANT_USER',null,90,'Reviewed correction','["fixture"]']);
        if ($approval !== null) {
            $this->insert('dual_approval_requests',[1,15,'TRANSFER_CORRECTION','float_transfer',2,str_repeat('b',64),90,
                $approval === 'PENDING' ? null:91,$approval, '2026-01-01T00:00:01Z',
                $approval === 'PENDING' ? null : '2026-01-01T01:00:00Z',
                $approval === 'EXECUTED' ? '2026-01-02T00:00:00Z' : null]);
        }
        if ($posted) {
            $this->leg(21,2,20,false,self::CORRECTION);
            $this->leg(22,2,10,true,self::CORRECTION);
        }
    }

    private function inspect(int $budget=20): Status
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        try {
            return $this->repository->inspect($budget);
        } finally {
            $this->pdo->exec('PRAGMA query_only=OFF');
        }
    }

    public function test_full_transfer_and_countertransfer_conserve_exact_value_despite_separate_recipient_recovery(): void
    {
        self::assertSame(Status::Empty,$this->inspect());
        $this->base();
        $this->correction();
        $this->insert('agent_float_ledger_entries',[1,35,20,'REVERSAL',null,'-300.00','ETB','recovery',null,null,500,null]);
        self::assertSame(Status::Verified,$this->inspect(4));
        self::assertSame(Status::Incomplete,$this->inspect(3));
        $this->pdo->exec('DELETE FROM public.float_transfers WHERE tenant_id=1 AND id=1');
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public function test_executed_correction_accepts_offset_normalized_approval_timing(): void
    {
        $this->base();
        $this->correction();
        $this->pdo->exec("UPDATE public.dual_approval_requests SET decided_at='2026-01-02T03:00:00+03:00', executed_at='2026-01-02T03:00:00+03:00'");
        self::assertSame(Status::Verified, $this->inspect());
    }

    public function test_pair_time_compares_the_exact_instant_across_stored_offsets(): void
    {
        $this->base();
        $this->pdo->exec("UPDATE public.agent_float_ledger_entries SET created_at='2026-01-01T03:00:00.000001+03:00' WHERE id=12");
        $this->pdo->exec("UPDATE public.float_transfers SET completed_at='2025-12-31T19:00:00.000001-05:00' WHERE id=1");
        self::assertSame(Status::Verified, $this->inspect());
        $this->pdo->exec("UPDATE public.float_transfers SET completed_at='2026-01-01T00:00:00.000002Z' WHERE id=1");
        self::assertSame(Status::Verified, $this->inspect());
    }

    public function test_foreign_rows_with_colliding_ids_cannot_supply_or_invalidate_a_pair(): void
    {
        $this->base();
        $this->leg(13,1,20,true,self::REF);
        $this->pdo->exec('UPDATE public.agent_float_ledger_entries SET tenant_id=2,id=12 WHERE id=13');
        self::assertSame(Status::Verified,$this->inspect());
        $this->pdo->exec('DELETE FROM public.agent_float_ledger_entries WHERE tenant_id=1 AND id=12');
        self::assertSame(Status::Inconsistent,$this->inspect());
        $this->context->clear();
        $this->context->bind(2);
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public static function states(): iterable
    {
        foreach (['DRAFT','APPROVAL_PENDING','APPROVED','REJECTED','WITHDRAWN','SUPERSEDED'] as $state) {
            yield $state => [$state];
        }
    }

    #[DataProvider('states')]
    public function test_each_unposted_case_has_no_legs_in_either_direction(string $state): void
    {
        $this->base();
        $this->correction($state);
        self::assertSame(Status::Verified,$this->inspect());
        $this->leg(15,2,10,true,self::CORRECTION);
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public function test_second_posted_correction_is_rejected_even_with_a_distinct_balanced_pair(): void
    {
        $this->base();
        $this->correction();
        $another = 'FT-01M2QJ2WP00000000000000003';
        $this->insert('float_transfers', [1,3,$another,'CORRECTION','POSTED',200,20,100,10,self::AMOUNT,'ETB',31,32,
            '2026-01-03','2026-01-03',1,16,str_repeat('c',64),'TENANT_USER',null,90,'Second attempt','["fixture"]']);
        $this->insert('dual_approval_requests',[1,16,'TRANSFER_CORRECTION','float_transfer',3,str_repeat('c',64),90,92,'EXECUTED', '2026-01-01T00:00:00Z', '2026-01-01T01:00:00Z', '2026-01-02T00:00:00Z']);
        $this->leg(31,3,20,false,$another);
        $this->leg(32,3,10,true,$another);
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public function test_historical_withdrawn_cases_do_not_use_the_posted_correction_slot(): void
    {
        $this->base();
        $this->correction();
        $another = 'FT-01M2QJ2WP00000000000000003';
        $this->insert('float_transfers', [1,3,$another,'CORRECTION','WITHDRAWN',200,20,100,10,self::AMOUNT,'ETB',null,null,
            null,null,1,null,str_repeat('c',64),'TENANT_USER',null,90,'Prior attempt','["fixture"]']);
        self::assertSame(Status::Verified,$this->inspect());
    }

    public static function badUnpostedAccounts(): iterable
    {
        yield 'missing' => ['DELETE FROM public.agent_float_accounts WHERE id=10'];
        yield 'foreign' => ['UPDATE public.agent_float_accounts SET tenant_id=2 WHERE id=10'];
        yield 'wrong agent' => ['UPDATE public.agent_float_accounts SET agent_id=300 WHERE id=20'];
        yield 'wrong currency' => ["UPDATE public.agent_float_accounts SET currency='USD' WHERE id=10"];
    }

    #[DataProvider('badUnpostedAccounts')]
    public function test_unposted_intent_retains_its_declared_account_identity(string $damage): void
    {
        $this->base();
        $this->pdo->exec("UPDATE public.float_transfers SET status='DRAFT',out_entry_id=NULL,in_entry_id=NULL,confirmed_at=NULL,completed_at=NULL");
        $this->pdo->exec('DELETE FROM public.agent_float_ledger_entries');
        self::assertSame(Status::Verified,$this->inspect());
        $this->pdo->exec($damage);
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public static function damaged(): iterable
    {
        yield 'orphan ledger leg' => ["UPDATE public.agent_float_ledger_entries SET transfer_id=999 WHERE id=11"];
        yield 'unattributed transfer' => ["UPDATE public.agent_float_ledger_entries SET transfer_id=NULL WHERE id=11"];
        yield 'duplicate incoming' => ['INSERT INTO public.agent_float_ledger_entries SELECT tenant_id,101,float_account_id,entry_type,transfer_id,amount,currency,operation_reference,transaction_reference,provider_operation_id,reversal_of,created_at FROM public.agent_float_ledger_entries WHERE id=12'];
        yield 'duplicate permanent reference on another type' => ["INSERT INTO public.agent_float_ledger_entries VALUES (1,101,10,'REVERSAL',NULL,'-1.00','ETB','".self::REF."-IN',NULL,NULL,100,NULL)"];
        yield 'wrong direction' => ["UPDATE public.agent_float_ledger_entries SET amount='1.00' WHERE id=11"];
        yield 'created float one cent' => ["UPDATE public.agent_float_ledger_entries SET amount='900719925474100.00' WHERE id=12"];
        yield 'provider entry' => ["UPDATE public.agent_float_ledger_entries SET provider_operation_id=1 WHERE id=12"];
        yield 'generic reversal link' => ["UPDATE public.agent_float_ledger_entries SET reversal_of=777 WHERE id=11"];
        yield 'finality ref' => ["UPDATE public.agent_float_ledger_entries SET transaction_reference='WD-test' WHERE id=12"];
        yield 'wrong suffix' => ["UPDATE public.agent_float_ledger_entries SET operation_reference='FT-test-IN' WHERE id=11"];
        yield 'wrong account' => ["UPDATE public.agent_float_ledger_entries SET float_account_id=10 WHERE id=12"];
        yield 'foreign account' => ["UPDATE public.agent_float_accounts SET tenant_id=2 WHERE id=10"];
        yield 'different agent' => ["UPDATE public.agent_float_accounts SET agent_id=100 WHERE id=20"];
        yield 'wrong currency' => ["UPDATE public.agent_float_ledger_entries SET currency='USD' WHERE id=12"];
        yield 'unknown catalog scale' => ["UPDATE public.float_transfers SET amount='1.1' WHERE id=1"];
        yield 'lost transfer link' => ["UPDATE public.float_transfers SET out_entry_id=NULL WHERE id=1"];
        yield 'same leg referenced' => ["UPDATE public.float_transfers SET out_entry_id=in_entry_id WHERE id=1"];
        yield 'transfer instant has no offset' => ["UPDATE public.float_transfers SET confirmed_at='2026-01-01 00:00:00' WHERE id=1"];
        yield 'completion precedes the admitted instant by one microsecond' => ["UPDATE public.float_transfers SET completed_at='2026-01-01T00:00:00Z' WHERE id=1"];
        yield 'malformed completion' => ["UPDATE public.float_transfers SET completed_at='tomorrow' WHERE id=1"];
        yield 'out leg time differs by one microsecond' => ["UPDATE public.agent_float_ledger_entries SET created_at='2026-01-01T00:00:00.000002Z' WHERE id=11"];
        yield 'in leg time is absent' => ["UPDATE public.agent_float_ledger_entries SET created_at=NULL WHERE id=12"];
        yield 'invalid timestamp state' => ["UPDATE public.float_transfers SET completed_at=NULL WHERE id=1"];
        yield 'duplicate identity' => ["INSERT INTO public.float_transfers SELECT * FROM public.float_transfers WHERE id=1"];
        yield 'duplicate reference' => ["UPDATE public.float_transfers SET reference='".self::REF."' WHERE id=2"];
        yield 'partial correction' => ["UPDATE public.float_transfers SET amount='100.00' WHERE id=2"];
        yield 'correction of correction' => ["UPDATE public.float_transfers SET correction_of_transfer_id=2 WHERE id=2"];
        yield 'same-direction correction' => ["UPDATE public.float_transfers SET source_account_id=10,destination_account_id=20 WHERE id=2"];
        yield 'different approval hash' => ["UPDATE public.dual_approval_requests SET payload_hash='bad'"];
        yield 'wrong approval resource' => ["UPDATE public.dual_approval_requests SET resource_type='debt_case'"];
        yield 'executed approval lacks decision time' => ["UPDATE public.dual_approval_requests SET decided_at=NULL"];
        yield 'executed approval lacks execution time' => ["UPDATE public.dual_approval_requests SET executed_at=NULL"];
        yield 'approval decided before creation' => ["UPDATE public.dual_approval_requests SET decided_at='2025-12-31T23:59:59Z'"];
        yield 'approval executed before decision' => ["UPDATE public.dual_approval_requests SET executed_at='2026-01-01T00:59:59.999999Z'"];
        yield 'approval decided after posting by one microsecond' => ["UPDATE public.dual_approval_requests SET decided_at='2026-01-02T00:00:00.000001Z',executed_at='2026-01-02T00:00:00.000001Z'"];
        yield 'approval consumed before transfer admission' => ["UPDATE public.dual_approval_requests SET executed_at='2026-01-01T23:59:59.999999Z'"];
        yield 'approval consumed after transfer completion' => ["UPDATE public.dual_approval_requests SET executed_at='2026-01-02T00:00:00.000001Z'"];
        yield 'approval execution is not a stored instant' => ["UPDATE public.dual_approval_requests SET executed_at='2026-01-02T00:00:00'"];
        yield 'approval not consumed' => ["UPDATE public.dual_approval_requests SET status='APPROVED'"];
        yield 'same maker checker' => ["UPDATE public.dual_approval_requests SET approved_by=initiated_by"];
        yield 'foreign approval' => ["UPDATE public.dual_approval_requests SET tenant_id=2"];
        yield 'wrong approval action' => ["UPDATE public.dual_approval_requests SET action_type='DEBT_WRITE_OFF'"];
        yield 'missing evidence' => ["UPDATE public.float_transfers SET evidence_refs='[]' WHERE id=2"];
        yield 'non-posted original' => ["UPDATE public.float_transfers SET status='DRAFT',out_entry_id=NULL,in_entry_id=NULL,completed_at=NULL WHERE id=1"];
    }

    #[DataProvider('damaged')]
    public function test_invalid_stored_relationship_is_rejected(string $statement): void
    {
        $this->base();
        $this->correction();
        $this->pdo->exec($statement);
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public function test_permanent_transfer_reference_without_any_case_or_typed_leg_is_inconsistent(): void
    {
        $this->insert('agent_float_ledger_entries',[1,73,20,'ADMIN_TOPUP',null,'3.00','ETB',
            '6f291f89-05cf-4186-8660-c6def83809d2',null,null,null,null]);
        self::assertSame(Status::Empty,$this->inspect());
        $this->insert('agent_float_ledger_entries',[1,74,20,'ADMIN_TOPUP',null,'3.00','ETB',
            self::REF.'-IN',null,null,null,null]);
        self::assertSame(Status::Inconsistent,$this->inspect());
    }

    public function test_normal_pairs_are_verifiable_without_access_to_approval_records(): void
    {
        $this->base();
        $this->pdo->exec('DROP TABLE public.dual_approval_requests');
        self::assertSame(Status::Verified,$this->inspect());
    }

    public function test_unavailable_ledger_source_throws_instead_of_confirming_no_transfers(): void
    {
        $this->pdo->exec('DROP TABLE public.agent_float_ledger_entries');
        $this->expectException(QueryException::class);
        $this->inspect();
    }
}
