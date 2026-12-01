<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use App\Modules\Agents\Application\Queries\AgentCapabilityObservation;
use App\Modules\Agents\Domain\ValueObjects\AgentStatus;
use App\Modules\Agents\Infrastructure\Repositories\TenantAgentStatusReader;
use Illuminate\Database\SQLiteConnection;
use LogicException;
use PDO;
use PHPUnit\Framework\TestCase;

final class TenantAgentStatusReaderTest extends TestCase
{
    public function test_staff_view_lifecycle_inputs_are_conditional_restricted_or_unavailable(): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agents (tenant_id INTEGER, id INTEGER, status TEXT);
            INSERT INTO public.agents VALUES (7,41,'SUSPENDED'),(7,42,'RISK_FROZEN'),(8,41,'ACTIVE');
            PRAGMA query_only=ON;
            SQL);
        $context = new TenantContext();
        $query = new AgentCapabilityObservation(new TenantAgentStatusReader(new SQLiteConnection($pdo), $context));
        $tenant = $context->bind(7);
        self::assertSame([
            'depositRouting' => 'restricted', 'withdrawalAssignment' => 'restricted',
            'submittedDeposit' => 'conditional', 'processingWithdrawal' => 'conditional',
            'manualDeposit' => 'restricted', 'topupRequest' => 'restricted',
            'cashoutRequest' => 'conditional', 'childTransfer' => 'restricted',
        ], $query->forAgent($tenant, 41));
        self::assertSame(['restricted'], array_values(array_unique($query->forAgent($tenant, 42) ?? [])));
        self::assertNull($query->forAgent($tenant, 43));
        $context->clear();
        self::assertSame(['conditional'], array_values(array_unique($query->forAgent($context->bind(8), 41) ?? [])));
    }

    public function test_profile_exposes_only_unambiguous_same_tenant_public_identity_and_lifecycle(): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agents (tenant_id INTEGER, id INTEGER, public_ref TEXT, status TEXT);
            INSERT INTO public.agents VALUES
                (7,4,'same','SUSPENDED'),(8,4,'same','RISK_FROZEN'),(7,5,'collision','ACTIVE'),
                (7,6,'collision','ACTIVE'),(7,7,'valid','UNKNOWN'),(7,8,' ','BLOCKED'),(7,9,'a','ACTIVE'),(7,9,'b','ACTIVE');
            PRAGMA query_only=ON;
            SQL);
        $context = new TenantContext();
        $reader = new TenantAgentStatusReader(new SQLiteConnection($pdo), $context);
        $east = $context->bind(7);
        $profile = $reader->profile($east, 4);
        self::assertNotNull($profile);
        self::assertSame('same', $profile->publicReference);
        self::assertSame(AgentStatus::Suspended, $profile->status);
        foreach ([0, 5, 6, 7, 8, 9, 10] as $id) {
            self::assertNull($reader->profile($east, $id));
        }
        $context->clear();
        self::assertSame(AgentStatus::RiskFrozen, $reader->profile($context->bind(8), 4)?->status);
        $this->expectException(TenantMismatchException::class);
        $reader->profile($east, 4);
    }

    public function test_scoped_exact_committed_observation_fails_closed_on_corrupt_or_missing_data(): void
    {
        $pdo = new PDO('sqlite::memory:');
        $pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agents (tenant_id INTEGER, id INTEGER, status TEXT);
            INSERT INTO public.agents VALUES (1,22,'PENDING'),(2,22,'BLOCKED'),(2,23,'ACTIVE'),
                (1,24,'ACTIVE '),(1,25,'ACTIVE'),(1,25,'SUSPENDED'),(1,26,NULL);
            PRAGMA query_only=ON;
            SQL);
        $context = new TenantContext();
        $reader = new TenantAgentStatusReader(new SQLiteConnection($pdo), $context);
        $tenant = $context->bind(1);
        self::assertSame(AgentStatus::Pending, $reader->observe($tenant, 22));
        foreach ([0, 23, 24, 25, 26] as $id) {
            self::assertNull($reader->observe($tenant, $id));
        }
        $context->clear();
        $other = $context->bind(2);
        self::assertSame(AgentStatus::Blocked, $reader->observe($other, 22));
        $pdo->exec('PRAGMA query_only=OFF');
        self::assertNull($reader->observe($other, 23));
        $pdo->exec('DROP TABLE public.agents; PRAGMA query_only=ON');
        self::assertNull($reader->observe($other, 23));

        $context->clear();
        $context->bind(1);
        $this->expectException(LogicException::class);
        $reader->observe($tenant, 22);
    }
}
