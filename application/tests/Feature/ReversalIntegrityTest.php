<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\AgentDebtWriteOffs\Infrastructure\Repositories\OriginalReversalInspection;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalStatus as Path;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\RecoveryReceiptStatus as Receipt;
use App\Modules\FloatLedger\Infrastructure\Repositories\RecoveryReceiptInspection;
use App\Modules\FloatLedger\Infrastructure\Repositories\StoredOriginalReversalReader;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class ReversalIntegrityTest extends TestCase
{
    private PDO $pdo;
    private TenantContext $context;
    private OriginalReversalInspection $lineage;
    private RecoveryReceiptInspection $receipts;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agent_float_accounts (tenant_id INTEGER, id INTEGER, currency TEXT);
            CREATE TABLE public.agent_float_ledger_entries (tenant_id INTEGER, float_account_id INTEGER, id INTEGER,
                entry_type TEXT, amount TEXT, currency TEXT, sequence INTEGER, reversal_of INTEGER, transfer_id INTEGER);
            CREATE TABLE public.pending_reversals (tenant_id INTEGER, float_account_id INTEGER, id INTEGER,
                original_ledger_entry_id INTEGER, amount TEXT, status TEXT, posted_reversal_entry_id INTEGER,
                posted_at TEXT, written_off_case_id INTEGER, written_off_at TEXT, created_at TEXT);
            CREATE TABLE public.debt_write_off_cases (tenant_id INTEGER, float_account_id INTEGER, original_ledger_entry_id INTEGER,
                id INTEGER, pending_reversal_id INTEGER, currency TEXT, amount TEXT, status TEXT, executed_at TEXT);
            CREATE TABLE public.obligation_evaluation_runs (tenant_id INTEGER, float_account_id INTEGER, operation_reference TEXT,
                outcome TEXT, available_before TEXT, available_after TEXT, stopped_at_obligation_id INTEGER, posted_items TEXT, executed_at TEXT);
            INSERT INTO public.agent_float_accounts VALUES (8,1,'ETB'),(8,2,'ETB'),(9,1,'ETB');
            INSERT INTO public.agent_float_ledger_entries VALUES
                (8,1,10,'ADMIN_TOPUP','10.00','ETB',1,NULL,NULL),
                (8,1,11,'WITHDRAWAL_CREDIT','4.00','ETB',2,NULL,NULL),
                (8,1,12,'ADJUSTMENT_CREDIT','3.00','ETB',3,NULL,NULL),
                (8,2,13,'TRANSFER_IN','1.00','ETB',1,NULL,5),
                (9,1,10,'ADJUSTMENT_DEBIT','-17.00','ETB',4,NULL,NULL),
                (9,1,20,'REVERSAL','17.00','ETB',5,10,NULL);
            SQL);
        $this->context = new TenantContext();
        $this->context->bind(8);
        $snapshot = new TenantReadSnapshot(new SQLiteConnection($this->pdo), $this->context);
        $reader = new StoredOriginalReversalReader($this->context);
        $this->lineage = new OriginalReversalInspection($snapshot, $reader);
        $this->receipts = new RecoveryReceiptInspection($snapshot, $reader);
    }

    private function posted(): void
    {
        $this->pdo->exec(<<<'SQL'
            INSERT INTO public.agent_float_ledger_entries VALUES
                (8,1,20,'REVERSAL','-10.00','ETB',4,10,NULL),
                (8,1,21,'REVERSAL','-4.00','ETB',5,11,NULL);
            INSERT INTO public.pending_reversals VALUES
                (8,1,31,10,'10.00','POSTED',20,'2026-11-24T12:00:00Z',NULL,NULL,'2026-11-22T00:00:00Z'),
                (8,1,32,11,'4.00','POSTED',21,'2026-11-24T12:00:00Z',NULL,NULL,'2026-11-22T00:00:00Z'),
                (8,1,33,12,'3.00','OUTSTANDING',NULL,NULL,NULL,NULL,'2026-11-23T00:00:00Z');
            INSERT INTO public.obligation_evaluation_runs VALUES (8,1,'evaluation','POSTED','16.99','2.99',33,
                '[{"pending_reversal_id":31,"ledger_entry_id":20,"amount":"10.00"},{"pending_reversal_id":32,"ledger_entry_id":21,"amount":"4.00"}]','2026-11-24T12:00:00Z');
            SQL);
    }

    private function writtenOff(): void
    {
        $this->pdo->exec(<<<'SQL'
            INSERT INTO public.pending_reversals VALUES
                (8,1,31,10,'10.00','WRITTEN_OFF',NULL,NULL,40,'2026-11-24T12:00:00Z','2026-11-22T00:00:00Z');
            INSERT INTO public.debt_write_off_cases VALUES (8,1,10,40,31,'ETB','10.00','EXECUTED','2026-11-24T12:00:00Z');
            SQL);
    }

    public function test_direct_reversal_is_full_tenant_and_account_scoped_and_reversal_is_not_an_eligible_original(): void
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        self::assertSame(Path::MissingOriginal, $this->lineage->inspect(2, 10));
        self::assertSame(Path::NoReversal, $this->lineage->inspect(1, 10));
        self::assertSame(Path::IneligibleOriginal, $this->lineage->inspect(2, 13));
        $this->context->clear();
        $this->context->bind(9);
        self::assertSame(Path::Direct, $this->lineage->inspect(1, 10));
        self::assertSame(Path::IneligibleOriginal, $this->lineage->inspect(1, 20));
        self::assertSame(Receipt::Missing, $this->receipts->inspect(1, 'evaluation', 1));
    }

    public function test_only_an_unclaimed_original_supplies_a_scoped_reversal_projection(): void
    {
        $reader = new StoredOriginalReversalReader($this->context);
        $tenant = $this->context->current();
        $db = new SQLiteConnection($this->pdo);
        $original = $reader->read($db, $tenant, 1, 10)->reversibleOriginal;
        self::assertNotNull($original);
        self::assertSame(10, $original->entryId);
        self::assertSame('10.00', $original->signedOriginalAmount->toString());
        $zero = Money::of('0', Currency::ETB);
        $balance = new FloatBalance(Money::of('13', Currency::ETB), $zero, Money::of('3', Currency::ETB));
        $after = $original->directBalanceAfter(new AccountFloatSnapshot(new FloatAccountKey($tenant, 1), $balance));
        self::assertSame('0.00', $after?->balance->available->toString());
        self::assertNull($reader->read($db, $tenant, 2, 10)->reversibleOriginal);
        self::assertNull($reader->read($db, $tenant, 2, 13)->reversibleOriginal);
        $this->writtenOff();
        self::assertNull($reader->read($db, $tenant, 1, 10)->reversibleOriginal);
    }

    public function test_posted_and_outstanding_paths_do_not_confuse_recipient_credit_with_debt_recovery(): void
    {
        $this->posted();
        $this->pdo->exec('PRAGMA query_only=ON');
        self::assertSame(Path::Posted, $this->lineage->inspect(1, 10));
        self::assertSame(Path::Outstanding, $this->lineage->inspect(1, 12));
        self::assertSame(Receipt::Incomplete, $this->receipts->inspect(1, 'evaluation', 1));
        self::assertSame(Receipt::RecordedItemsConsistent, $this->receipts->inspect(1, 'evaluation', 2));
    }

    public function test_receipt_stopped_obligation_can_later_settle(): void
    {
        $this->posted();
        $this->pdo->exec("UPDATE public.pending_reversals SET status='POSTED', posted_reversal_entry_id=22, posted_at='2026-11-26T01:00:00Z' WHERE id=33;
            INSERT INTO public.agent_float_ledger_entries VALUES (8,1,22,'REVERSAL','-3.00','ETB',8,12,NULL); PRAGMA query_only=ON");
        self::assertSame(Receipt::RecordedItemsConsistent, $this->receipts->inspect(1, 'evaluation', 2));
    }

    public function test_earliest_obligation_can_stop_a_noop_evaluation(): void
    {
        $this->pdo->exec(<<<'SQL'
            INSERT INTO public.pending_reversals VALUES
                (8,1,31,10,'10.00','OUTSTANDING',NULL,NULL,NULL,NULL,'2026-11-22T00:00:00Z');
            INSERT INTO public.obligation_evaluation_runs VALUES (8,1,'no-op','NO_OP','1.00','1.00',31,'[]','2026-11-24T12:00:00Z');
            PRAGMA query_only=ON;
            SQL);
        self::assertSame(Receipt::RecordedItemsConsistent, $this->receipts->inspect(1, 'no-op', 1));
    }

    public function test_an_unlisted_older_open_obligation_precludes_positive_fifo_evidence(): void
    {
        $this->posted();
        $this->pdo->exec("INSERT INTO public.pending_reversals VALUES
            (8,1,34,15,'100.00','OUTSTANDING',NULL,NULL,NULL,NULL,'2026-11-21T00:00:00Z'); PRAGMA query_only=ON");
        self::assertSame(Receipt::Incomplete, $this->receipts->inspect(1, 'evaluation', 5));
    }

    public function test_duplicate_receipt_key_in_one_tenant_across_accounts_is_rejected(): void
    {
        $this->posted();
        $this->pdo->exec("INSERT INTO public.obligation_evaluation_runs SELECT 9, 2, operation_reference,
            outcome, available_before, available_after, stopped_at_obligation_id, posted_items, executed_at FROM public.obligation_evaluation_runs;
            PRAGMA query_only=ON");
        self::assertSame(Receipt::RecordedItemsConsistent, $this->receipts->inspect(1, 'evaluation', 2));
        self::assertSame(Receipt::Missing, $this->receipts->inspect(2, 'evaluation', 2));
        $this->pdo->exec('PRAGMA query_only=OFF; UPDATE public.obligation_evaluation_runs SET tenant_id=8 WHERE tenant_id=9; PRAGMA query_only=ON');
        self::assertSame(Receipt::Inconsistent, $this->receipts->inspect(1, 'evaluation', 2));
    }

    #[DataProvider('separateReceiptClaims')]
    public function test_an_obligation_and_its_ledger_debit_can_be_claimed_by_only_one_staff_receipt(string $other, Receipt $expected): void
    {
        $this->posted();
        $add = $this->pdo->prepare("INSERT INTO public.obligation_evaluation_runs VALUES
            (8,1,'second-intent','POSTED','16.99','2.99',NULL,?,'2026-11-25T12:00:00Z')");
        $add->execute([$other]);
        $this->pdo->exec('PRAGMA query_only=ON');
        self::assertSame($expected, $this->receipts->inspect(1, 'evaluation', 3));
    }

    /** @return array<string,array{string,Receipt}> */
    public static function separateReceiptClaims(): array
    {
        return [
            'repeat obligation' => ['[{"pending_reversal_id":31,"ledger_entry_id":23,"amount":"10.00"}]', Receipt::Inconsistent],
            'repeat ledger debit' => ['[{"pending_reversal_id":34,"ledger_entry_id":20,"amount":"10.00"}]', Receipt::Inconsistent],
            'independent references' => ['[{"pending_reversal_id":45,"ledger_entry_id":22,"amount":"5.00"}]', Receipt::RecordedItemsConsistent],
            'unreadable competing list' => ['bad-json', Receipt::Incomplete],
        ];
    }

    public function test_other_noop_receipts_preserve_the_original_recovery_and_the_read_budget(): void
    {
        $this->posted();
        $this->pdo->exec("INSERT INTO public.obligation_evaluation_runs VALUES
            (8,1,'later-noop','NO_OP','2.99','2.99',33,'[]','2026-11-26T12:00:00Z'); PRAGMA query_only=ON");
        self::assertSame(Receipt::RecordedItemsConsistent, $this->receipts->inspect(1, 'evaluation', 2));
        $this->pdo->exec("PRAGMA query_only=OFF; INSERT INTO public.obligation_evaluation_runs SELECT tenant_id,float_account_id,
            'another-noop',outcome,available_before,available_after,stopped_at_obligation_id,posted_items,executed_at
            FROM public.obligation_evaluation_runs WHERE operation_reference='later-noop';
            INSERT INTO public.obligation_evaluation_runs SELECT tenant_id,float_account_id,'third-noop',outcome,
            available_before,available_after,stopped_at_obligation_id,posted_items,executed_at FROM public.obligation_evaluation_runs
            WHERE operation_reference='later-noop'; PRAGMA query_only=ON");
        self::assertSame(Receipt::Incomplete, $this->receipts->inspect(1, 'evaluation', 2));
    }

    #[DataProvider('postedDefects')]
    public function test_rejects_broken_reversal_and_obligation_linkage(string $sql): void
    {
        $this->posted();
        $this->pdo->exec($sql.'; PRAGMA query_only=ON');
        self::assertSame(Path::Inconsistent, $this->lineage->inspect(1, 10));
    }

    /** @return array<string,array{string}> */
    public static function postedDefects(): array
    {
        return [
            'partial debit' => ["UPDATE public.agent_float_ledger_entries SET amount='-9.99' WHERE tenant_id=8 AND id=20"],
            'wrong sign' => ["UPDATE public.agent_float_ledger_entries SET amount='10.00' WHERE tenant_id=8 AND id=20"],
            'wrong currency' => ["UPDATE public.agent_float_ledger_entries SET currency='USD' WHERE tenant_id=8 AND id=20"],
            'earlier entry' => ["UPDATE public.agent_float_ledger_entries SET sequence=1 WHERE tenant_id=8 AND id=20"],
            'malformed sequence' => ["UPDATE public.agent_float_ledger_entries SET sequence='2x' WHERE tenant_id=8 AND id=20"],
            'different account' => ["UPDATE public.agent_float_ledger_entries SET float_account_id=2 WHERE tenant_id=8 AND id=20"],
            'foreign reversal' => ["UPDATE public.agent_float_ledger_entries SET tenant_id=99 WHERE tenant_id=8 AND id=20"],
            'orphan' => ["DELETE FROM public.agent_float_ledger_entries WHERE tenant_id=8 AND id=10"],
            'second obligation' => ["INSERT INTO public.pending_reversals SELECT * FROM public.pending_reversals WHERE id=31"],
            'second reversal' => ["INSERT INTO public.agent_float_ledger_entries SELECT * FROM public.agent_float_ledger_entries WHERE tenant_id=8 AND id=20"],
            'second claim' => ["UPDATE public.pending_reversals SET posted_reversal_entry_id=20 WHERE id=32"],
            'nonreversal' => ["UPDATE public.agent_float_ledger_entries SET entry_type='ADMIN_DEDUCTION' WHERE tenant_id=8 AND id=20"],
            'unsettled debt with posting' => ["UPDATE public.pending_reversals SET status='OUTSTANDING',posted_reversal_entry_id=NULL,posted_at=NULL WHERE id=31"],
            'wrong posted link' => ["UPDATE public.pending_reversals SET posted_reversal_entry_id=21 WHERE id=31"],
            'partial debt' => ["UPDATE public.pending_reversals SET amount='9.99' WHERE id=31"],
            'illegal transfer reversal' => ["UPDATE public.agent_float_ledger_entries SET entry_type='TRANSFER_IN',transfer_id=1 WHERE tenant_id=8 AND id=10"],
            'reversal of reversal' => ["UPDATE public.agent_float_ledger_entries SET entry_type='REVERSAL',reversal_of=9 WHERE tenant_id=8 AND id=10"],
        ];
    }

    #[DataProvider('writtenOffCases')]
    public function test_written_off_requires_exact_executed_case_and_no_reversal(string $sql, Path $expected): void
    {
        $this->writtenOff();
        $this->pdo->exec($sql.'; PRAGMA query_only=ON');
        self::assertSame($expected, $this->lineage->inspect(1, 10));
    }

    /** @return array<string,array{string,Path}> */
    public static function writtenOffCases(): array
    {
        return [
            'full case with no posting' => ['', Path::WrittenOff],
            'only approved' => ["UPDATE public.debt_write_off_cases SET status='APPROVED'", Path::Inconsistent],
            'wrong original' => ['UPDATE public.debt_write_off_cases SET original_ledger_entry_id=11', Path::Inconsistent],
            'cross tenant' => ['UPDATE public.debt_write_off_cases SET tenant_id=9', Path::Inconsistent],
            'wrong amount' => ["UPDATE public.debt_write_off_cases SET amount='10.01'", Path::Inconsistent],
            'stray case' => ['DELETE FROM public.pending_reversals', Path::Inconsistent],
            'double execution' => ['INSERT INTO public.debt_write_off_cases SELECT * FROM public.debt_write_off_cases', Path::Inconsistent],
            'late reversal' => ["INSERT INTO public.agent_float_ledger_entries VALUES (8,1,20,'REVERSAL','-10.00','ETB',4,10,NULL)", Path::Inconsistent],
        ];
    }

    #[DataProvider('receiptDefects')]
    public function test_rejects_malformed_or_contradictory_permanent_receipts(string $sql): void
    {
        $this->posted();
        $this->pdo->exec($sql.'; PRAGMA query_only=ON');
        self::assertSame(Receipt::Inconsistent, $this->receipts->inspect(1, 'evaluation', 5));
    }

    /** @return array<string,array{string}> */
    public static function receiptDefects(): array
    {
        return [
            'repeated receipt identity' => ['INSERT INTO public.obligation_evaluation_runs SELECT * FROM public.obligation_evaluation_runs'],
            'object' => ["UPDATE public.obligation_evaluation_runs SET posted_items='{}'"],
            'invalid JSON' => ["UPDATE public.obligation_evaluation_runs SET posted_items='{'"],
            'incorrect status' => ["UPDATE public.obligation_evaluation_runs SET outcome='NO_OP'"],
            'missing linkage' => ["UPDATE public.pending_reversals SET posted_reversal_entry_id=NULL WHERE id=32"],
            'incorrect decimal' => ["UPDATE public.obligation_evaluation_runs SET posted_items=replace(posted_items,'4.00','4.01')"],
            'repeat item' => ["UPDATE public.obligation_evaluation_runs SET posted_items=replace(replace(posted_items,'32','31'),'21','20')"],
            'FIFO inversion' => ["UPDATE public.pending_reversals SET created_at='2026-11-21T00:00:00Z' WHERE id=32"],
            'wrong balance' => ["UPDATE public.obligation_evaluation_runs SET available_after='2.98'"],
            'unfit item' => ["UPDATE public.obligation_evaluation_runs SET available_before='13.99'"],
            'affordable stop' => ["UPDATE public.obligation_evaluation_runs SET available_before='17.00',available_after='3.00'"],
            'older stop' => ["UPDATE public.pending_reversals SET created_at='2026-11-21T00:00:00Z' WHERE id=33"],
            'bad timestamp' => ["UPDATE public.pending_reversals SET created_at='now' WHERE id=31"],
            'wrong sequence' => ['UPDATE public.agent_float_ledger_entries SET sequence=6 WHERE tenant_id=8 AND id=21'],
            'stop not found' => ['UPDATE public.obligation_evaluation_runs SET stopped_at_obligation_id=77'],
        ];
    }
}
