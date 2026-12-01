<?php

declare(strict_types=1);

namespace Tests\Fixtures\Funding;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Infrastructure\Repositories\StoredFundingApprovals;
use App\Modules\Files\Application\PersistedProofReader;
use App\Modules\Files\Domain\ValueObjects\FundingProofFile;
use App\Modules\Files\Domain\ValueObjects\ProofStorageVersion;
use App\Modules\Files\Infrastructure\Repositories\StoredFundingProofReader;
use App\Modules\FloatLedger\Infrastructure\Repositories\FundingPostingObservation;
use App\Modules\FundingRequests\Application\Contracts\FundingLifecycleObservation;
use App\Modules\FundingRequests\Domain\ValueObjects\FundingPayload;
use App\Modules\FundingRequests\Infrastructure\Repositories\FundingDigestHistory;
use App\Modules\FundingRequests\Infrastructure\Repositories\FundingLifecycleReader;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use RuntimeException;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

/** All funds, private file bytes, approval actors and policy history are isolated SQLite fixtures. */
final readonly class OfflineFundingLifecycle
{
    public const REFERENCE = 'FR-01K00000000000000000000001';
    public const UUID = '00000000-0000-4000-8000-000000000041';
    public const BYTES = 'synthetic immutable funding proof';
    public OfflineProviderDatabase $db;
    public FundingLifecycleReader $reader;
    public FundingDigestHistory $history;
    public DateTimeImmutable $cutoff;

    public function __construct(string $scenario = 'dual-executed')
    {
        $this->db = new OfflineProviderDatabase();
        $this->cutoff = new DateTimeImmutable(self::at(8));
        $this->install();
        [$status,$approval,$proof,$kind] = match ($scenario) {
            'submitted-pending' => ['SUBMITTED','NONE','UPLOADED','TOPUP'],
            'dual-pending' => ['APPROVED','PENDING','AVAILABLE','CASHOUT'],
            'dual-approved' => ['APPROVED','APPROVED','AVAILABLE','CASHOUT'],
            'dual-executed' => ['EXECUTED','EXECUTED','AVAILABLE','CASHOUT'],
            'single-executed' => ['EXECUTED','NONE','AVAILABLE','TOPUP'],
            'expired-approval' => ['UNDER_REVIEW','EXPIRED','AVAILABLE','CASHOUT'],
            'rejected-quarantine' => ['REJECTED','NONE','QUARANTINED','TOPUP'],
            'withdrawn' => ['WITHDRAWN','REJECTED','AVAILABLE','CASHOUT'],
            'rejected-resubmittable' => ['REJECTED','NONE','AVAILABLE','TOPUP'],
            'permitted-absent' => ['SUBMITTED','NONE','ABSENT','TOPUP'],
            'expired-file' => ['EXECUTED','EXECUTED','EXPIRED','CASHOUT'],
            default => throw new InvalidArgumentException('Unknown offline funding scenario.'),
        };
        $object = $this->object($this->db->tenant,41,self::UUID,'version-one');
        $digest = $proof === 'ABSENT' ? null : hash('sha256',self::BYTES);
        $payload = new FundingPayload($kind,Money::of('120.00',Currency::ETB),'bank-slip',$digest);
        $reviewer = in_array($status,['SUBMITTED','REJECTED'],true) ? null : 51;
        $executed = $status === 'EXECUTED';
        $rejected = $status === 'REJECTED';
        $last = $status === 'SUBMITTED' ? 0 : 6;
        $this->db->store('INSERT INTO public.float_funding_requests VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
            [7,41,self::REFERENCE,21,$kind,'120.00','ETB','bank-slip',$digest === null ? null : $object->key,$digest,
            $payload->hash,$status,$reviewer,$executed ? 53 : ($rejected ? 52 : null),($executed || $rejected) ? self::at(6) : null,
            $rejected ? 'internal review reason' : null,$rejected ? ($proof === 'QUARANTINED' ? 0 : 1) : null,
            $approval === 'NONE' ? null : 61,$executed ? 71 : null,$executed ? self::at(6) : null,
            self::at(0),self::at($last),'2026-09-01T16:00:00Z']);
        if ($digest !== null) {
            $pending = $proof === 'UPLOADED';
            $this->db->store('INSERT INTO public.fixture_file_rows VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                [7,41,$object->key,self::UUID,'version-one',strlen(self::BYTES),$digest,'2026-09-01T11:59:00Z',$proof,
                $pending ? 'PENDING' : ($proof === 'QUARANTINED' ? 'FAILED' : 'PASSED'),$pending ? null : 'version-one',
                $pending ? null : $digest,$pending ? null : self::at(1),$proof === 'EXPIRED' ? self::at(7) : null]);
            $this->db->store('INSERT INTO public.fixture_bytes VALUES (?,?,?)',[$object->key,'version-one',self::BYTES]);
        }
        if ($proof === 'QUARANTINED') {
            $this->db->store('INSERT INTO public.funding_proof_blocklist VALUES (7,?,41,52,?)',[$digest,self::at(6)]);
        }
        if ($approval !== 'NONE') {
            $this->db->store('INSERT INTO public.dual_approval_requests VALUES (7,61,?,?,?,?,?,?,?,?,?,?)',
                ['FUNDING_REQUEST_APPROVE','FUNDING_REQUEST',41,$payload->hash,$approval,52,
                in_array($approval,['APPROVED','EXECUTED'],true) ? 53 : null,self::at(2),$approval === 'PENDING' ? null : self::at($approval === 'EXECUTED' ? 5 : 6),
                $executed ? self::at(6) : null]);
        }
        if ($executed) {
            $this->db->store("INSERT INTO public.agent_float_ledger_entries VALUES
                (7,71,31,?,?,?,'ETB','TENANT_USER',53,?,NULL,NULL,NULL,NULL)",
                ['FFR-'.self::REFERENCE,$kind === 'CASHOUT' ? 'ADMIN_DEDUCTION' : 'ADMIN_TOPUP',$kind === 'CASHOUT' ? '-120.00' : '120.00',self::at(6)]);
        }
        $this->db->store('INSERT INTO public.fixture_policy VALUES (7,41,?,?)',[$proof === 'ABSENT' ? 1 : 0,$kind === 'TOPUP' ? 1 : 0]);
        $this->history = new FundingDigestHistory($this->db->snapshot,50);
        $bytes = new PersistedProofReader($this->db->context,'offline',function (string $key,string $version) {
            $records = $this->db->connection->select('SELECT content FROM public.fixture_bytes WHERE object_key=? AND version=? LIMIT 2',[$key,$version],false);
            if (count($records) !== 1) { throw new RuntimeException('Missing fixture proof bytes.'); }
            $stream = fopen('php://memory','w+b');
            if ($stream === false) { throw new RuntimeException('Fixture stream unavailable.'); }
            fwrite($stream,$records[0]->content);
            rewind($stream);
            return $stream;
        });
        $policy = static fn (Connection $db,TenantId $tenant,int $id) =>
            $db->selectOne('SELECT proof_optional, single_topup FROM public.fixture_policy WHERE tenant_id=? AND id=?',[$tenant->value,$id],false);
        $this->reader = new FundingLifecycleReader($this->db->snapshot,
            new StoredFundingProofReader($this->db->snapshot,'offline',$bytes,$this->file(...),4096),
            new StoredFundingApprovals($this->db->snapshot,'FUNDING_REQUEST',32),
            new FundingPostingObservation($this->db->snapshot),$this->history,
            static fn ($db,$tenant,$id) => $policy($db,$tenant,$id)?->proof_optional === 1,
            static fn ($db,$tenant,$id) => $policy($db,$tenant,$id)?->single_topup === 1);
    }

    public function observe(?int $agentId = null): ?FundingLifecycleObservation
    {
        return $this->db->snapshot->run(fn (Connection $db,TenantId $tenant) =>
            $this->reader->inspectOnPrimary($db,$tenant,41,$this->cutoff,$agentId));
    }

    public static function at(int $minute): string
    {
        return sprintf('2026-09-01T12:%02d:00Z',$minute);
    }

    private function object(TenantId $tenant,int $id,string $uuid,string $version): ProofStorageVersion
    {
        return new ProofStorageVersion($tenant,'offline','funding_request',$id,$this->cutoff,$uuid,$version);
    }

    private function file(Connection $db,TenantId $tenant,int $id,string $key): ?FundingProofFile
    {
        $rows = $db->select('SELECT * FROM public.fixture_file_rows WHERE tenant_id=? AND request_id=? AND object_key=? LIMIT 2',
            [$tenant->value,$id,$key],false);
        if (count($rows) !== 1) { return null; }
        $r = $rows[0];
        $obj = $this->object($tenant,$id,$r->uuid,$r->version);
        $scan = $r->scan_version === null || $r->scan_digest === null ? null
            : $this->object($tenant,$id,$r->uuid,$r->scan_version)->receipt($r->scan_digest);
        return new FundingProofFile($obj,$r->size,$r->digest,StoredInstant::parse($r->completed_at),$r->status,$r->scan_status,
            $scan,$r->scanned_at === null ? null : StoredInstant::parse($r->scanned_at),
            $r->expired_at === null ? null : StoredInstant::parse($r->expired_at));
    }

    private function install(): void
    {
        $this->db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            CREATE TABLE public.float_funding_requests (tenant_id INTEGER,id INTEGER,reference TEXT,agent_id INTEGER,kind TEXT,amount TEXT,
             currency TEXT,agent_bank_ref TEXT,proof_object_key TEXT,proof_digest TEXT,payload_hash TEXT,status TEXT,
             reviewer_id INTEGER,decided_by INTEGER,decided_at TEXT,decision_reason TEXT,rejection_resubmittable INTEGER,
             dual_approval_request_id INTEGER,executed_ledger_entry_id INTEGER,executed_at TEXT,created_at TEXT,updated_at TEXT,review_sla_at TEXT);
            CREATE TABLE public.funding_proof_blocklist (tenant_id INTEGER,proof_digest TEXT,source_request_id INTEGER,created_by INTEGER,created_at TEXT);
            CREATE TABLE public.dual_approval_requests (tenant_id INTEGER,id INTEGER,action_type TEXT,resource_type TEXT,resource_id INTEGER,
             payload_hash TEXT,status TEXT,initiated_by INTEGER,approved_by INTEGER,created_at TEXT,decided_at TEXT,executed_at TEXT);
            CREATE TABLE public.agent_float_accounts (tenant_id INTEGER,id INTEGER,agent_id INTEGER,currency TEXT);
            INSERT INTO public.agent_float_accounts VALUES (7,31,21,'ETB');
            CREATE TABLE public.agent_float_ledger_entries (tenant_id INTEGER,id INTEGER,float_account_id INTEGER,operation_reference TEXT,
             entry_type TEXT,amount TEXT,currency TEXT,actor_type TEXT,actor_id INTEGER,created_at TEXT,transaction_reference TEXT,
             provider_operation_id INTEGER,transfer_id INTEGER,reversal_of INTEGER);
            CREATE TABLE public.fixture_file_rows (tenant_id INTEGER,request_id INTEGER,object_key TEXT,uuid TEXT,version TEXT,size INTEGER,
             digest TEXT,completed_at TEXT,status TEXT,scan_status TEXT,scan_version TEXT,scan_digest TEXT,scanned_at TEXT,expired_at TEXT);
            CREATE TABLE public.fixture_bytes (object_key TEXT,version TEXT,content TEXT);
            CREATE TABLE public.fixture_policy (tenant_id INTEGER,id INTEGER,proof_optional INTEGER,single_topup INTEGER);
            PRAGMA query_only=ON;
            SQL);
    }
}
