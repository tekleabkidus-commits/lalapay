<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Deposits\Infrastructure\Repositories\DepositReservationSource;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountIntegrityObservation;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountIntegrityStatus;
use App\Modules\FloatLedger\Infrastructure\Repositories\LedgerReplayRepository;
use App\Modules\ManualDeposits\Infrastructure\Repositories\ManualDepositReservationSource;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class AccountReservationIntegrityTest extends TestCase
{
    private PDO $pdo;
    private TenantContext $tenant;
    private LedgerReplayRepository $ledger;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agent_float_accounts(tenant_id INTEGER,id INTEGER,agent_id INTEGER,currency TEXT,ledger_balance TEXT,last_sequence INTEGER);
            CREATE TABLE public.agent_float_ledger_entries(tenant_id INTEGER,id INTEGER,float_account_id INTEGER,sequence INTEGER,
                entry_type TEXT,amount TEXT,balance_after TEXT,currency TEXT,transaction_reference TEXT);
            CREATE TABLE public.routing_exposures(tenant_id INTEGER,id INTEGER,float_account_id INTEGER,deposit_id INTEGER,
                amount TEXT,released_amount TEXT,status TEXT);
            CREATE TABLE public.float_holds(tenant_id INTEGER,id INTEGER,float_account_id INTEGER,source_type TEXT,source_id INTEGER,
                amount TEXT,status TEXT,converted_ledger_entry_id INTEGER);
            CREATE TABLE public.deposit_requests(tenant_id INTEGER,id INTEGER,reference TEXT,requested_amount TEXT,confirmed_amount TEXT,currency TEXT,status TEXT);
            CREATE TABLE public.deposit_assignments(tenant_id INTEGER,deposit_id INTEGER,agent_id INTEGER);
            CREATE TABLE public.manual_deposits(tenant_id INTEGER,id INTEGER,agent_id INTEGER,reference TEXT,amount TEXT,currency TEXT,status TEXT);

            INSERT INTO public.agent_float_accounts VALUES (1,4,7,'ETB','90071992547409.93',2),(2,4,7,'ETB','0.00',0);
            INSERT INTO public.agent_float_ledger_entries VALUES
                (1,10,4,1,'ADMIN_TOPUP','90071992547410.00','90071992547410.00','ETB',NULL),
                (1,11,4,2,'DEPOSIT_DEBIT','-0.07','90071992547409.93','ETB','DP-2');
            INSERT INTO public.deposit_requests VALUES
                (1,1,'DP-1','30.00',NULL,'ETB','AWAITING_PAYMENT'),(1,2,'DP-2','10.00','0.07','ETB','CONFIRMED'),
                (1,3,'DP-3','2.00',NULL,'ETB','RECOVERY_PENDING'),(1,4,'DP-4','5.00',NULL,'ETB','EXPIRED');
            INSERT INTO public.deposit_assignments VALUES (1,1,7),(1,2,7),(1,3,7),(1,4,7);
            INSERT INTO public.manual_deposits VALUES (1,1,7,'MD-1','10.01','ETB','HARD_HOLD_CREATED');
            INSERT INTO public.routing_exposures VALUES
                (1,1,4,1,'30.00','0.00','ACTIVE'),(1,2,4,2,'10.00','9.93','PARTIALLY_CONVERTED'),
                (1,3,4,3,'2.00','0.00','CONVERTED_TO_HOLD'),(1,4,4,4,'5.00','0.00','RELEASED');
            INSERT INTO public.float_holds VALUES (1,1,4,'DEPOSIT',2,'0.07','CONVERTED',11),(1,2,4,'DEPOSIT',3,'3.00','ACTIVE',NULL),
                (1,3,4,'MANUAL_DEPOSIT',1,'10.01','ACTIVE',NULL);
            SQL);
        $this->tenant = new TenantContext();
        $this->tenant->bind(1);
        $this->ledger = new LedgerReplayRepository(new SQLiteConnection($this->pdo), $this->tenant);
    }

    private function inspect(int $entries = 2, int $reservations = 7, int $account = 4): AccountIntegrityObservation
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        return $this->ledger->inspectAccount($account, $entries, $reservations,
            new DepositReservationSource($this->tenant), new ManualDepositReservationSource($this->tenant));
    }

    public function test_account_balances_use_exact_currency_only_active_rows_and_one_tenant(): void
    {
        $result = $this->inspect();
        self::assertSame(AccountIntegrityStatus::Verified, $result->status);
        self::assertSame('30.00', $result->balance?->activeExposure->toString());
        self::assertSame('13.01', $result->balance?->activeHolds->toString());
        self::assertSame('90071992547366.92', $result->balance?->available->toString());

        $this->tenant->clear();
        $this->tenant->bind(2);
        self::assertSame('0.00', $this->inspect()->balance?->available->toString());
        self::assertSame(AccountIntegrityStatus::MissingAccount, $this->inspect(account: 8)->status);
    }

    public function test_clipped_ledgers_reservations_and_unavailable_owner_or_storage_do_not_publish_balances(): void
    {
        foreach ([$this->inspect(entries: 1), $this->inspect(reservations: 6), $this->inspect(reservations: 2)] as $truncated) {
            self::assertSame(AccountIntegrityStatus::Incomplete, $truncated->status);
            self::assertNull($truncated->balance);
        }
        self::assertSame(AccountIntegrityStatus::Unavailable, $this->ledger->inspectAccount(4, 2, 7)->status);
        $this->pdo->exec('PRAGMA query_only=OFF; DROP TABLE public.deposit_assignments');
        $result = $this->inspect();
        self::assertSame(AccountIntegrityStatus::Unavailable, $result->status);
        self::assertNull($result->balance);
    }

    public function test_provider_only_unassigned_and_manual_draft_have_no_reservation_requirement(): void
    {
        $this->pdo->exec("INSERT INTO public.deposit_requests VALUES (1,9,'DP-9','190.00','190.00','ETB','CONFIRMED');
            INSERT INTO public.manual_deposits VALUES (1,9,7,'MD-9','190.00','ETB','DRAFT');
            INSERT INTO public.manual_deposits VALUES (1,10,8,'MD-10','9.00','ETB','HARD_HOLD_CREATED')");
        self::assertSame(AccountIntegrityStatus::Verified, $this->inspect()->status);
    }

    public function test_failed_provider_preserves_converted_exposure_and_released_hold(): void
    {
        $this->pdo->exec("UPDATE public.deposit_requests SET status='FAILED_PROVIDER' WHERE id=3;
            UPDATE public.float_holds SET status='RELEASED' WHERE id=2");
        self::assertSame(AccountIntegrityStatus::Verified, $this->inspect()->status);
        $this->pdo->exec("PRAGMA query_only=OFF; UPDATE public.routing_exposures SET status='RELEASED' WHERE id=3");
        self::assertSame(AccountIntegrityStatus::Inconsistent, $this->inspect()->status);
        $this->pdo->exec("PRAGMA query_only=OFF; DELETE FROM public.float_holds WHERE id=2");
        self::assertSame(AccountIntegrityStatus::Inconsistent, $this->inspect()->status);
    }

    public function test_owner_inventory_lookahead_without_any_reservations_is_incomplete(): void
    {
        $this->pdo->exec("INSERT INTO public.manual_deposits VALUES
            (2,1,7,'MD-1','7.00','ETB','RECOVERY_PENDING'),(2,2,7,'MD-2','1.00','ETB','RECOVERY_PENDING')");
        $this->tenant->clear();
        $this->tenant->bind(2);
        self::assertSame(AccountIntegrityStatus::Incomplete, $this->inspect(reservations: 1)->status);
        self::assertSame(AccountIntegrityStatus::Inconsistent, $this->inspect(reservations: 2)->status);
        self::assertSame(AccountIntegrityStatus::Unavailable, $this->ledger->inspectAccount(4, 2, 7)->status);
    }

    #[DataProvider('damagedEvidence')]
    public function test_inconsistent_account_cannot_expose_a_balance(string $change): void
    {
        $this->pdo->exec($change);
        $result = $this->inspect(entries: 10, reservations: 12);
        self::assertSame(AccountIntegrityStatus::Inconsistent, $result->status);
        self::assertNull($result->balance);
    }

    /** @return array<string, array{string}> */
    public static function damagedEvidence(): array
    {
        return [
            'duplicate agent currency account' => ["INSERT INTO public.agent_float_accounts VALUES(1,5,7,'ETB','0.00',0)"],
            'duplicate scoped account id' => ["INSERT INTO public.agent_float_accounts VALUES(1,4,8,'ETB','0.00',0)"],
            'projection drift' => ["UPDATE public.agent_float_accounts SET ledger_balance='1.00' WHERE tenant_id=1"],
            'missing sequence' => ["UPDATE public.agent_float_ledger_entries SET sequence=4 WHERE id=11"],
            'allocation exceeds available' => ["UPDATE public.routing_exposures SET amount='90071992547409.93' WHERE id=1;
                UPDATE public.deposit_requests SET requested_amount='90071992547409.93' WHERE id=1"],
            'fraction scale' => ["UPDATE public.routing_exposures SET released_amount='0.000' WHERE id=1"],
            'active exposure of terminal parent' => ["UPDATE public.deposit_requests SET status='EXPIRED' WHERE id=1"],
            'active hold of terminal parent' => ["UPDATE public.manual_deposits SET status='FAILED_PROVIDER'"],
            'hold amount different from manual source' => ["UPDATE public.manual_deposits SET amount='1.01'"],
            'missing agent identifier' => ['UPDATE public.manual_deposits SET agent_id=NULL'],
            'noncanonical agent identifier' => ["UPDATE public.manual_deposits SET agent_id='0007x'"],
            'missing source status' => ['UPDATE public.deposit_requests SET status=NULL WHERE id=1'],
            'missing reference' => ['UPDATE public.manual_deposits SET reference=NULL'],
            'source tenant mismatch' => ['UPDATE public.deposit_requests SET tenant_id=2 WHERE id=1'],
            'assignment owner mismatch' => ['UPDATE public.deposit_assignments SET agent_id=88 WHERE deposit_id=1'],
            'assignment tenant mismatch' => ['UPDATE public.deposit_assignments SET tenant_id=2 WHERE deposit_id=1'],
            'source currency mismatch' => ["UPDATE public.manual_deposits SET currency='USD'"],
            'duplicate exposure across accounts' => ["INSERT INTO public.routing_exposures VALUES(1,5,8,1,'30.00','0.00','ACTIVE')"],
            'duplicate hold across accounts' => ["INSERT INTO public.float_holds VALUES(1,4,8,'MANUAL_DEPOSIT',1,'10.01','ACTIVE',NULL)"],
            'conversion entry reused across accounts' => ["INSERT INTO public.float_holds VALUES(1,4,8,'DEPOSIT',9,'0.07','CONVERTED',11)"],
            'delta off by one cent' => ["UPDATE public.routing_exposures SET released_amount='9.92' WHERE id=2"],
            'downward treated as full conversion' => ["UPDATE public.routing_exposures SET status='CONVERTED_TO_HOLD' WHERE id=2"],
            'assigned local source only exists in foreign tenant' => ["INSERT INTO public.deposit_assignments VALUES (1,5,7);
                INSERT INTO public.deposit_requests VALUES (2,5,'DP-foreign','5.00',NULL,'ETB','AWAITING_PAYMENT')"],
            'assigned source has no parent or exposure' => ['INSERT INTO public.deposit_assignments VALUES (1,5,7)'],
            'agent manual source with missing currency and no hold' => ["INSERT INTO public.manual_deposits VALUES (1,10,7,'MD-extra','1.00',NULL,'RECOVERY_PENDING')"],
            'agent manual source wrong currency and no hold' => ["INSERT INTO public.manual_deposits VALUES (1,10,7,'MD-extra','1.00','USD','RECOVERY_PENDING')"],
            'agent manual source missing lifecycle' => ["INSERT INTO public.manual_deposits VALUES (1,10,7,'MD-extra','1.00','ETB',NULL)"],
            'assigned deposit completely lacks exposure' => ['DELETE FROM public.routing_exposures WHERE id=1'],
            'pending manual deposit completely lacks hold' => ['DELETE FROM public.float_holds WHERE id=3'],
            'missing both exposure and hold' => ['DELETE FROM public.routing_exposures WHERE id=3; DELETE FROM public.float_holds WHERE id=2'],
            'missing exposure for routed hold' => ['DELETE FROM public.routing_exposures WHERE id=3'],
            'no hold for converted exposure' => ['DELETE FROM public.float_holds WHERE id=2'],
            'finality debit orphan' => ['DELETE FROM public.float_holds WHERE id=1'],
            'finality source reference mismatch' => ["UPDATE public.agent_float_ledger_entries SET transaction_reference='DP-other' WHERE id=11"],
            'converted wrong debit type' => ["UPDATE public.agent_float_ledger_entries SET entry_type='MANUAL_DEPOSIT_DEBIT' WHERE id=11"],
            'converted wrong amount' => ["UPDATE public.float_holds SET amount='0.08' WHERE id=1"],
            'wrong parent confirmed amount' => ["UPDATE public.deposit_requests SET confirmed_amount='0.08' WHERE id=2"],
            'entry on foreign account' => ["UPDATE public.agent_float_ledger_entries SET float_account_id=9 WHERE id=11"],
            'active hold with converted entry' => ["UPDATE public.float_holds SET converted_ledger_entry_id=10 WHERE id=3"],
            'missing source' => ['DELETE FROM public.manual_deposits'],
            'negative release' => ["UPDATE public.routing_exposures SET released_amount='-0.01' WHERE id=1"],
        ];
    }
}
