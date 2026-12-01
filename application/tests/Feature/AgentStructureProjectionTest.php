<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\AgentHierarchy\Infrastructure\Repositories\CurrentHierarchyReader;
use App\Modules\AgentPaymentAccounts\Domain\Rules\AccountCeilingGuard;
use DomainException;
use Illuminate\Database\SQLiteConnection;
use InvalidArgumentException;
use LengthException;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;
use UnexpectedValueException;

#[RequiresPhpExtension('pdo_sqlite')]
final class AgentStructureProjectionTest extends TestCase
{
    private PDO $pdo;
    private CurrentHierarchyReader $reader;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.agent_hierarchy_current (tenant_id INTEGER, agent_id INTEGER, parent_agent_id INTEGER);
            INSERT INTO public.agent_hierarchy_current VALUES (1,1,NULL),(1,2,1),(1,3,2),(1,4,NULL),(2,4,7),(2,7,NULL);
            SQL);
        $context = new TenantContext();
        $context->bind(1);
        $this->reader = new CurrentHierarchyReader(new TenantReadSnapshot(new SQLiteConnection($this->pdo), $context));
    }

    public function test_projection_moves_a_subtree_leaving_the_observed_tree_intact(): void
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $tree = $this->reader->observe(4);
        $branch = $tree->withParent(2, 4, true, 3);
        self::assertSame([2,3], $tree->descendantIds(1));
        self::assertSame([], $branch->descendantIds(1));
        self::assertSame([2,3], $branch->descendantIds(4));
        $detached = $branch->withParent(2, null);
        self::assertSame([3], $detached->descendantIds(2));
        self::assertSame([], $detached->descendantIds(4));
    }

    public static function invalidMoves(): array
    {
        return [
            'self-parent' => [1,1,true,10], 'direct cycle' => [2,3,true,10], 'deep cycle' => [1,3,true,10],
            'foreign parent' => [4,7,true,5], 'foreign child' => [7,null,true,5],
            'sub-agent parent disabled' => [4,2,false,5],
            'moving parent exceeds depth for its descendants' => [1,4,true,3],
            'zero levels' => [2,4,true,0],
        ];
    }

    #[DataProvider('invalidMoves')]
    public function test_invalid_reparent_is_rejected(int $child, ?int $parent, bool $multi, int $levels): void
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $tree = $this->reader->observe(4);
        $this->expectException(DomainException::class);
        $tree->withParent($child, $parent, $multi, $levels);
    }

    public static function corruptTrees(): array
    {
        return [
            ["INSERT INTO public.agent_hierarchy_current VALUES (1,1,4)", UnexpectedValueException::class],
            ["UPDATE public.agent_hierarchy_current SET parent_agent_id=7 WHERE tenant_id=1 AND agent_id=2", DomainException::class],
            ["UPDATE public.agent_hierarchy_current SET parent_agent_id=3 WHERE tenant_id=1 AND agent_id=1", DomainException::class],
        ];
    }

    #[DataProvider('corruptTrees')]
    public function test_bad_current_topology_has_no_projection(string $sql, string $error): void
    {
        $this->pdo->exec($sql);
        $this->pdo->exec('PRAGMA query_only=ON');
        $this->expectException($error);
        $this->reader->observe(6);
    }

    public function test_truncated_tenant_forest_has_no_projection(): void
    {
        $this->pdo->exec('PRAGMA query_only=ON');
        $this->expectException(LengthException::class);
        $this->reader->observe(3);
    }

    public function test_ceiling_guard_for_additional_accounts_and_activations(): void
    {
        $baseline = new AccountCeilingGuard();
        self::assertTrue($baseline->canStoreAdditional(5));
        self::assertFalse($baseline->canStoreAdditional(6));
        self::assertTrue($baseline->canActivateAdditional(2,0));
        self::assertFalse($baseline->canActivateAdditional(3,0));
        self::assertFalse($baseline->canActivateAdditional(1,1));
        $configured = new AccountCeilingGuard(2,5);
        self::assertFalse($configured->canStoreAdditional(2));
        self::assertTrue($configured->canActivateAdditional(4,0));
        self::assertFalse($configured->canActivateAdditional(4,1));
        $this->expectException(InvalidArgumentException::class);
        $baseline->canActivateAdditional(0,1);
    }
}
