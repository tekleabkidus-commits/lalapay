<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Domain\ValueObjects\TenantPermissionCeiling;
use App\Modules\Authorization\Infrastructure\Repositories\CurrentTenantStaffPermissions;
use App\Modules\Identity\Infrastructure\Repositories\CurrentTenantStaff;
use App\Modules\FundingRequests\Domain\ValueObjects\FundingPayload;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Funding\OfflineFundingLifecycle as Fixture;

final class FundingLifecycleReaderTest extends TestCase
{
    /** @return iterable<string,array{string,string,string,string,bool,?bool}> */
    public static function outcomes(): iterable
    {
        yield ['submitted-pending','SUBMITTED','UPLOADED','NONE',false,null];
        yield ['dual-pending','APPROVED','AVAILABLE','PENDING',false,null];
        yield ['dual-approved','APPROVED','AVAILABLE','APPROVED',false,null];
        yield ['expired-approval','UNDER_REVIEW','AVAILABLE','EXPIRED',false,null];
        yield ['withdrawn','WITHDRAWN','AVAILABLE','REJECTED',false,null];
        yield ['rejected-quarantine','REJECTED','QUARANTINED','NONE',false,false];
        yield ['rejected-resubmittable','REJECTED','AVAILABLE','NONE',false,true];
        yield ['single-executed','EXECUTED','AVAILABLE','NONE',true,null];
        yield ['dual-executed','EXECUTED','AVAILABLE','EXECUTED',true,null];
        yield ['permitted-absent','SUBMITTED','ABSENT','NONE',false,null];
        yield ['expired-file','EXECUTED','EXPIRED','EXECUTED',true,null];
    }

    #[DataProvider('outcomes')]
    public function test_current_outcome(string $scenario,string $state,string $proof,string $approval,bool $posted,?bool $reuse): void
    {
        $fixture = new Fixture($scenario);
        $value = $fixture->observe(21);
        self::assertNotNull($value);
        self::assertSame([Fixture::REFERENCE,'120.00','ETB',$state,$proof,$approval,$posted,$reuse],
            [$value->reference,$value->amount,$value->currency,$value->status,$value->proof,$value->approval,$value->posted,$value->resubmittable]);
        self::assertEquals(new DateTimeImmutable('2026-09-01T16:00:00Z'),$value->reviewSlaAt);
        self::assertNull($fixture->observe(22));
        self::assertEquals($value,$fixture->observe(21));
        self::assertStringNotContainsString('bank-slip',serialize($value));
        self::assertStringNotContainsString('internal review reason',serialize($value));
    }

    /** @return iterable<string,array{string,string}> */
    public static function inconsistentRows(): iterable
    {
        yield 'same-size bytes changed after seal' => ['dual-executed',"UPDATE public.fixture_bytes SET content=upper(content)"];
        yield 'upload still in progress' => ['submitted-pending',"UPDATE public.fixture_file_rows SET status='UPLOADING'"];
        yield 'file-row subject changed' => ['dual-executed',"UPDATE public.fixture_file_rows SET request_id=42"];
        yield 'file-row tenant changed' => ['dual-executed',"UPDATE public.fixture_file_rows SET tenant_id=8"];
        yield 'file receipt changed' => ['dual-executed',"UPDATE public.fixture_file_rows SET digest=lower(hex(zeroblob(32)))"];
        yield 'scan opened other immutable version' => ['dual-executed',"UPDATE public.fixture_file_rows SET scan_version='old'"];
        yield 'scan found different bytes' => ['dual-executed',"UPDATE public.fixture_file_rows SET scan_digest=lower(hex(zeroblob(32)))"];
        yield 'successful scan arrived after maker' => ['dual-executed',"UPDATE public.fixture_file_rows SET scanned_at='2026-09-01T12:03:00Z'"];
        yield 'scan before completion' => ['dual-executed',"UPDATE public.fixture_file_rows SET scanned_at='2026-09-01T11:58:00Z'"];
        yield 'upload after submission' => ['submitted-pending',"UPDATE public.fixture_file_rows SET completed_at='2026-09-01T12:00:01Z'"];
        yield 'pending scan cannot authorize review' => ['submitted-pending',"UPDATE public.float_funding_requests SET status='UNDER_REVIEW',reviewer_id=51"];
        yield 'expiry before decision' => ['expired-file',"UPDATE public.fixture_file_rows SET expired_at='2026-09-01T12:04:00Z'"];
        yield 'expired uncorroborated version' => ['expired-file',"UPDATE public.fixture_file_rows SET scan_version='replaced'"];
        yield 'failure later than rejection' => ['rejected-quarantine',"UPDATE public.fixture_file_rows SET scanned_at='2026-09-01T12:07:00Z'"];
        yield 'quarantine cannot be resubmittable' => ['rejected-quarantine',"UPDATE public.float_funding_requests SET rejection_resubmittable=1"];
        yield 'staff rejection lost decider' => ['rejected-resubmittable','UPDATE public.float_funding_requests SET decided_by=NULL'];
        yield 'expired return has unrelated decider' => ['expired-approval',"UPDATE public.float_funding_requests SET decided_by=71,decided_at='2026-09-01T12:06:00Z'"];
        yield 'duplicate permanent reference' => ['dual-executed','INSERT INTO public.float_funding_requests (tenant_id,id,reference) SELECT tenant_id,99,reference FROM public.float_funding_requests'];
        yield 'entry claimed by other request' => ['dual-executed',"INSERT INTO public.float_funding_requests (tenant_id,id,reference,executed_ledger_entry_id) VALUES (7,99,'FR-01K00000000000000000000002',71)"];
        yield 'missing permanent block' => ['rejected-quarantine','DELETE FROM public.funding_proof_blocklist'];
        yield 'block points to another request' => ['rejected-quarantine','UPDATE public.funding_proof_blocklist SET source_request_id=42'];
        yield 'missing policy for proofless submission' => ['permitted-absent','DELETE FROM public.fixture_policy'];
        yield 'missing decision-time single-approver eligibility' => ['single-executed','DELETE FROM public.fixture_policy'];
        yield 'tampered bank reference' => ['dual-executed',"UPDATE public.float_funding_requests SET agent_bank_ref='bank-slip-2'"];
        yield 'tampered amount retains original seal' => ['dual-executed',"UPDATE public.float_funding_requests SET amount='119.99'"];
        yield 'tampered approval seal' => ['dual-executed',"UPDATE public.dual_approval_requests SET payload_hash=lower(hex(zeroblob(32)))"];
        yield 'wrong subject' => ['dual-executed','UPDATE public.dual_approval_requests SET resource_id=42'];
        yield 'wrong resource type' => ['dual-executed',"UPDATE public.dual_approval_requests SET resource_type='TRANSFER'"];
        yield 'wrong approval action' => ['dual-executed',"UPDATE public.dual_approval_requests SET action_type='TRANSFER_CORRECTION'"];
        yield 'maker is checker' => ['dual-executed','UPDATE public.dual_approval_requests SET initiated_by=approved_by'];
        yield 'cashout reviewer is maker' => ['dual-executed','UPDATE public.float_funding_requests SET reviewer_id=52'];
        yield 'cashout reviewer is checker' => ['dual-executed','UPDATE public.float_funding_requests SET reviewer_id=53'];
        yield 'executing actor was not checker' => ['dual-executed','UPDATE public.float_funding_requests SET decided_by=59'];
        yield 'pending approval cannot be spent' => ['dual-executed',"UPDATE public.dual_approval_requests SET status='PENDING',approved_by=NULL,decided_at=NULL,executed_at=NULL"];
        yield 'withdrawal must settle link' => ['withdrawn',"UPDATE public.dual_approval_requests SET status='PENDING',decided_at=NULL"];
        yield 'expiry after return' => ['expired-approval',"UPDATE public.dual_approval_requests SET decided_at='2026-09-01T12:07:00Z'"];
        yield 'missing linked approval' => ['dual-executed','DELETE FROM public.dual_approval_requests'];
        yield 'cannot clear cashout link' => ['dual-executed','UPDATE public.float_funding_requests SET dual_approval_request_id=NULL'];
        yield 'orphaned second pending attempt' => ['dual-pending','INSERT INTO public.dual_approval_requests SELECT tenant_id,62,action_type,resource_type,resource_id,payload_hash,status,initiated_by,approved_by,created_at,decided_at,executed_at FROM public.dual_approval_requests'];
        yield 'ledger missing' => ['dual-executed','DELETE FROM public.agent_float_ledger_entries'];
        yield 'wrong amount sign' => ['dual-executed',"UPDATE public.agent_float_ledger_entries SET amount='120.00'"];
        yield 'wrong movement type' => ['dual-executed',"UPDATE public.agent_float_ledger_entries SET entry_type='ADJUSTMENT_DEBIT'"];
        yield 'wrong resource reference' => ['dual-executed',"UPDATE public.agent_float_ledger_entries SET operation_reference='manual'"];
        yield 'wrong entry ID' => ['dual-executed','UPDATE public.float_funding_requests SET executed_ledger_entry_id=72'];
        yield 'nonstaff actor' => ['dual-executed',"UPDATE public.agent_float_ledger_entries SET actor_type='AGENT'"];
        yield 'nonmatching actor' => ['dual-executed','UPDATE public.agent_float_ledger_entries SET actor_id=54'];
        yield 'another agent account' => ['dual-executed','UPDATE public.agent_float_accounts SET agent_id=22'];
        yield 'duplicate posting' => ['dual-executed','INSERT INTO public.agent_float_ledger_entries SELECT * FROM public.agent_float_ledger_entries'];
        yield 'posting belongs to a provider operation' => ['dual-executed','UPDATE public.agent_float_ledger_entries SET provider_operation_id=11'];
        yield 'posting contradicts timestamp' => ['dual-executed',"UPDATE public.agent_float_ledger_entries SET created_at='2026-09-01T12:04:00Z'"];
        yield 'pending request has stranded financial effect' => ['submitted-pending',"INSERT INTO public.agent_float_ledger_entries (tenant_id,id,operation_reference) VALUES (7,72,'FFR-".Fixture::REFERENCE."')"];
        yield 'review SLA predates creation' => ['dual-pending',"UPDATE public.float_funding_requests SET review_sla_at='2026-09-01T11:40:00Z'"];
        yield 'unknown lifecycle' => ['submitted-pending',"UPDATE public.float_funding_requests SET status='DONE'"];
    }

    #[DataProvider('inconsistentRows')]
    public function test_contradictory_siblings_refuse_the_observation(string $scenario,string $mutation): void
    {
        $fixture = new Fixture($scenario);
        $fixture->db->store($mutation);
        self::assertNull($fixture->observe());
    }

    public function test_review_history_discloses_only_earlier_closed_requests_and_cannot_accept_overlapping_reuse(): void
    {
        $fixture = new Fixture('dual-pending');
        $prior = 'FR-01K00000000000000000000000';
        $fixture->db->store(<<<'SQL'
            INSERT INTO public.float_funding_requests (tenant_id,id,reference,agent_id,proof_digest,status,created_at,updated_at,rejection_resubmittable)
            SELECT tenant_id,40,?,22,proof_digest,'REJECTED','2026-09-01T12:20:00+01','2026-09-01T11:59:00Z',1 FROM public.float_funding_requests
            SQL,[$prior]);
        $fixture->db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            CREATE TABLE public.tenant_users (id INTEGER,tenant_id INTEGER,status TEXT,mfa_enrolled INTEGER);
            CREATE TABLE public.permissions (id INTEGER,key TEXT,saas_only INTEGER);
            CREATE TABLE public.platform_grant_boundaries (permission_id INTEGER);
            CREATE TABLE public.roles (id INTEGER,tenant_id INTEGER,active INTEGER,is_template INTEGER);
            CREATE TABLE public.role_permissions (role_id INTEGER,permission_id INTEGER);
            CREATE TABLE public.user_roles (user_realm TEXT,user_id INTEGER,role_id INTEGER);
            CREATE TABLE public.user_permission_overrides (user_realm TEXT,user_id INTEGER,permission_id INTEGER,effect TEXT);
            INSERT INTO public.tenant_users VALUES (51,7,'ACTIVE',1),(52,7,'ACTIVE',1),(53,8,'ACTIVE',1);
            INSERT INTO public.permissions VALUES (1,'funding_requests.review',0);
            INSERT INTO public.platform_grant_boundaries VALUES (1);
            INSERT INTO public.roles VALUES (70,7,1,0);
            INSERT INTO public.user_roles VALUES ('TENANT',51,70),('TENANT',53,70);
            INSERT INTO public.role_permissions VALUES (70,1);
            PRAGMA query_only=ON;
            SQL);
        $access = new CurrentTenantStaffPermissions($fixture->db->connection,$fixture->db->context,
            (new CurrentTenantStaff($fixture->db->context))->activeMfaEnrollment(...),
            static fn (Connection $db,TenantId $tenant) => new TenantPermissionCeiling($tenant,['funding_requests.review']));
        $observe = fn (string $realm='TENANT',int $staff=51) => $fixture->history->forReviewer($access,$fixture->db->tenant,$realm,$staff,41,$fixture->cutoff);
        self::assertNull($observe('AGENT',51));
        self::assertNull($observe('SAAS',51));
        self::assertNull($observe('TENANT',52));
        self::assertNull($observe('TENANT',53));
        self::assertSame([['reference'=>$prior,'status'=>'REJECTED','crossAgent'=>true,'elevatedS22'=>true]],$observe());
        self::assertNotNull($fixture->observe(21));
        self::assertStringNotContainsString($prior,serialize($fixture->observe(21)));
        $fixture->db->store("UPDATE public.float_funding_requests SET updated_at='2026-09-01T12:00:00.000001Z' WHERE id=40");
        self::assertNull($observe());
        self::assertNull($fixture->observe());
        $fixture->db->store("UPDATE public.float_funding_requests SET updated_at='2026-09-01T11:59:00Z' WHERE id=40");
        $fixture->db->store('UPDATE public.float_funding_requests SET proof_object_key=NULL WHERE id=41');
        self::assertNull($observe());
        $fixture->db->store("UPDATE public.float_funding_requests SET proof_digest=NULL,updated_at='2026-09-01T12:08:00.000001Z' WHERE id=41");
        self::assertNull($observe());
    }

    public function test_prior_expiry_may_be_replaced_by_a_new_bound_approval_after_the_previous_decision(): void
    {
        $fixture = new Fixture('dual-executed');
        $fixture->db->store(<<<'SQL'
            INSERT INTO public.dual_approval_requests SELECT tenant_id,60,action_type,resource_type,resource_id,payload_hash,
             'EXPIRED',54,NULL,'2026-09-01T12:01:00Z','2026-09-01T12:02:00Z',NULL FROM public.dual_approval_requests
            SQL);
        self::assertSame('EXECUTED',$fixture->observe()?->approval);
        $fixture->db->store("UPDATE public.dual_approval_requests SET decided_at='2026-09-01T12:02:00.000001Z' WHERE id=60");
        self::assertNull($fixture->observe());
    }

    public function test_expired_history_is_observable_but_a_still_linked_expired_approval_cannot_back_execution(): void
    {
        $fixture = new Fixture('single-executed');
        $fixture->db->store(<<<'SQL'
            INSERT INTO public.dual_approval_requests SELECT tenant_id,61,'FUNDING_REQUEST_APPROVE','FUNDING_REQUEST',id,payload_hash,
                'EXPIRED',54,NULL,'2026-09-01T12:01:00Z','2026-09-01T12:02:00Z',NULL FROM public.float_funding_requests
            SQL);
        self::assertSame('EXPIRED',$fixture->observe()?->approval);
        $fixture->db->store('UPDATE public.float_funding_requests SET dual_approval_request_id=61');
        self::assertNull($fixture->observe());
    }

    public function test_automatic_quarantine_rejection_can_have_no_human_decider(): void
    {
        $fixture = new Fixture('rejected-quarantine');
        $fixture->db->store('UPDATE public.float_funding_requests SET decided_by=NULL');
        self::assertSame('REJECTED',$fixture->observe()?->status);
    }

    public function test_unspent_approved_attempt_can_be_decided_after_funding_queue_row_last_changed(): void
    {
        $fixture = new Fixture('dual-approved');
        $fixture->db->store("UPDATE public.float_funding_requests SET updated_at='2026-09-01T12:02:00Z'");
        self::assertSame('APPROVED',$fixture->observe()?->approval);
        $fixture->db->store("UPDATE public.dual_approval_requests SET decided_at='2026-09-01T12:08:00.000001Z'");
        self::assertNull($fixture->observe());
    }

    public function test_storage_expiry_preserves_independently_recorded_posting_and_immutable_scan_evidence(): void
    {
        $fixture = new Fixture('expired-file');
        $fixture->db->store('DELETE FROM public.fixture_bytes');
        self::assertTrue($fixture->observe()?->posted);
    }

    public function test_retention_receipt_cannot_reuse_an_old_binding_with_the_same_numeric_tenant(): void
    {
        $fixture = new Fixture('expired-file');
        $old = TenantId::fromInt(7);
        $object = new \App\Modules\Files\Domain\ValueObjects\ProofStorageVersion($old,'offline','funding_request',41,
            $fixture->cutoff,Fixture::UUID,'version-one');
        $digest = hash('sha256',Fixture::BYTES);
        $file = new \App\Modules\Files\Domain\ValueObjects\FundingProofFile($object,strlen(Fixture::BYTES),$digest,
            new DateTimeImmutable(Fixture::at(0)),'EXPIRED','PASSED',$object->receipt($digest),
            new DateTimeImmutable(Fixture::at(1)),new DateTimeImmutable(Fixture::at(7)));
        $reader = new \App\Modules\Files\Infrastructure\Repositories\StoredFundingProofReader($fixture->db->snapshot,'offline',
            new \App\Modules\Files\Application\PersistedProofReader($fixture->db->context,'offline',
                static fn () => self::fail('Expired storage should remain untouched.')),static fn () => $file,4096);
        self::assertNull($fixture->db->snapshot->run(fn (Connection $db,TenantId $tenant) =>
            $reader->observe($db,$tenant,41,$object->key,$digest,new DateTimeImmutable(Fixture::at(0)),$fixture->cutoff)));
    }

    public function test_payload_pins_exact_money_and_preserves_null_and_strings_without_separator_aliasing(): void
    {
        $amount = Money::of('120',Currency::ETB);
        $one = new FundingPayload('TOPUP',$amount,null,null);
        self::assertSame(hash('sha256','["TOPUP","120.00","ETB",null,null]'),$one->hash);
        self::assertNotSame($one->hash,(new FundingPayload('TOPUP',$amount,'',null))->hash);
        self::assertNotSame($one->hash,(new FundingPayload('CASHOUT',$amount,null,null))->hash);
    }
}
