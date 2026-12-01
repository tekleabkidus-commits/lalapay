<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Deposits\Infrastructure\Repositories\AgentPendingDepositReader;
use App\Modules\FeatureToggles\Application\Contracts\FeatureDependencies;
use App\Modules\FeatureToggles\Application\Contracts\FeatureKey;
use App\Modules\FeatureToggles\Infrastructure\Repositories\DatabaseFeatureGate;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class ActorAdministrativeObservationTest extends TestCase
{
    #[DataProvider('flagCases')]
    public function test_feature_read_resolves_boundary_and_saved_toggle_independently(string $mutation, ?array $expected): void
    {
        $pdo = $this->fixture(['offline-tenant-feature.sql'], $mutation);
        $context = new TenantContext();
        $context->bind(1);
        $deps = new class implements FeatureDependencies {
            public function metFor(TenantId $tenant, FeatureKey $key, ?int $agentId): bool { throw new \LogicException('Unexpected dependency'); }
        };
        $gate = new DatabaseFeatureGate(new SQLiteConnection($pdo),$context,$deps);
        self::assertSame($expected,$gate->playerCancellationConfiguration());
    }

    public function test_case_insensitive_storage_never_aliases_a_catalog_identity(): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec("ATTACH DATABASE ':memory:' AS public");
        $fixture = (string) file_get_contents(__DIR__.'/../Fixtures/offline-tenant-feature.sql');
        $pdo->exec(str_replace('key TEXT','key TEXT COLLATE NOCASE',$fixture));
        $pdo->exec("UPDATE public.platform_feature_boundaries SET key='AGENT_TOPUP_REQUESTS' WHERE tenant_id=1 AND key='agent_topup_requests';
            UPDATE public.tenant_features SET key='PLAYER_WITHDRAWAL_CANCEL' WHERE tenant_id=1 AND key='player_withdrawal_cancel';
            PRAGMA query_only=ON");
        $context = new TenantContext();
        $context->bind(1);
        $deps = new class implements FeatureDependencies {
            public function metFor(TenantId $tenant, FeatureKey $key, ?int $agentId): bool { throw new \LogicException('Unexpected dependency'); }
        };
        $gate = new DatabaseFeatureGate(new SQLiteConnection($pdo),$context,$deps);
        self::assertNull($gate->fundingConfiguration());
        self::assertNull($gate->playerCancellationConfiguration());
    }

    public static function flagCases(): iterable
    {
        yield ['',['enableable'=>true,'configured'=>true,'effective'=>true]];
        yield ["DELETE FROM public.platform_feature_boundaries WHERE tenant_id=1",['enableable'=>false,'configured'=>true,'effective'=>false]];
        yield ["DELETE FROM public.tenant_features WHERE tenant_id=1",['enableable'=>true,'configured'=>null,'effective'=>false]];
        yield ["UPDATE public.tenant_features SET enabled=0",['enableable'=>true,'configured'=>false,'effective'=>false]];
        yield ["UPDATE public.tenant_features SET enabled='invalid'",null];
        yield ['INSERT INTO public.tenant_features SELECT * FROM public.tenant_features WHERE tenant_id=1',null];
        yield ['INSERT INTO public.platform_feature_boundaries SELECT * FROM public.platform_feature_boundaries',null];
    }

    #[DataProvider('assignmentCases')]
    public function test_actor_read_checks_owner_and_limits_and_never_returns_foreign_records(string $mutation, string $kind): void
    {
        $pdo = $this->fixture(['offline-agent-financial.sql','offline-pending-work.sql'], $mutation);
        $context = new TenantContext();
        $context->bind(1);
        $reader = new AgentPendingDepositReader(new TenantReadSnapshot(new SQLiteConnection($pdo),$context));
        $read = $reader->read(4,new DateTimeImmutable('2026-12-01T00:00:00Z'),1);
        if ($kind === 'none') {
            self::assertSame([],$read);
        } elseif ($kind === 'unavailable') {
            self::assertNull($read);
        } else {
            self::assertSame([['reference'=>'DP-01M2QJ2WP00000000000000001','status'=>$kind,'requested'=>'10.00',
                'assignedAt'=>$kind === 'AWAITING_PAYMENT' ? '2026-11-30T23:55:00.000000Z' : '2026-11-30T09:30:00.000000Z']],$read);
        }
    }
    public static function assignmentCases(): iterable
    {
        yield ["UPDATE public.deposit_requests SET status='AWAITING_PAYMENT',updated_at='2026-11-30T23:55:00Z',
                expiry_at='2026-12-01T00:06:00Z' WHERE id=1;
                UPDATE public.deposit_assignments SET assigned_at='2026-11-30T23:55:00Z' WHERE deposit_id=1;
                DELETE FROM public.deposit_payment_submissions WHERE deposit_id=1",'AWAITING_PAYMENT'];
        yield ["UPDATE public.deposit_requests SET status='AWAITING_PAYMENT'; DELETE FROM public.deposit_payment_submissions",'unavailable'];
        yield ['DELETE FROM public.deposit_payment_submissions','unavailable'];
        yield ["UPDATE public.deposit_payment_submissions SET submitted_at='2026-11-30T09:41:00Z'",'unavailable'];
        yield ['INSERT INTO public.deposit_payment_submissions SELECT * FROM public.deposit_payment_submissions','unavailable'];
        yield ["UPDATE public.deposit_requests SET status='PAYMENT_SUBMITTED' WHERE id=1",'PAYMENT_SUBMITTED'];
        yield ["UPDATE public.deposit_requests SET status='CONFIRMED' WHERE id=1",'none'];
        yield ['DELETE FROM public.deposit_assignments WHERE agent_id=4','none'];
        yield ['UPDATE public.deposit_assignments SET agent_id=9 WHERE agent_id=4','none'];
        yield ['UPDATE public.deposit_requests SET tenant_id=2 WHERE id=1','unavailable'];
        yield ["UPDATE public.deposit_requests SET requested_amount='.30' WHERE id=1",'unavailable'];
        yield ["UPDATE public.deposit_assignments SET assigned_at='2026-12-01T00:00:01Z'",'unavailable'];
        yield ["UPDATE public.deposit_requests SET status='UNKNOWN' WHERE id=1",'unavailable'];
        yield ["UPDATE public.deposit_requests SET reference='internal 33' WHERE id=1",'unavailable'];
        yield ['INSERT INTO public.deposit_assignments SELECT 1,1,7,assigned_at FROM public.deposit_assignments WHERE agent_id=4','unavailable'];
        yield ['UPDATE public.deposit_assignments SET agent_id=4 WHERE agent_id=6','unavailable'];
        yield ["UPDATE public.deposit_requests SET status='CONFIRMED' WHERE id=37;
            UPDATE public.deposit_assignments SET agent_id=4 WHERE deposit_id=37",'PAYMENT_SUBMITTED'];
    }

    private function fixture(array $files,string $mutation): PDO
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec("ATTACH DATABASE ':memory:' AS public");
        foreach ($files as $file) {
            $pdo->exec((string) file_get_contents(__DIR__.'/../Fixtures/'.$file));
        }
        if ($mutation !== '') {
            $pdo->exec($mutation);
        }
        $pdo->exec('PRAGMA query_only=ON');
        return $pdo;
    }
}
