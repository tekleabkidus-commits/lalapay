<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\PostgresConnection;
use Illuminate\Support\Collection;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

final class TenantCursorTest extends TestCase
{
    private PostgresConnection $db;
    private TenantContext $context;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static fn () => throw new LogicException('No database I/O')])
            ->onlyMethods(['cursor'])->getMock();
        $resolver = new ConnectionResolver(['cursor-fixture' => $this->db]);
        $resolver->setDefaultConnection('cursor-fixture');
        Model::setConnectionResolver($resolver);
        Model::setEventDispatcher($this->app['events']);
        $this->context = $this->app->make(TenantContext::class);
        $this->context->bind(17);
    }

    protected function tearDown(): void
    {
        Model::clearBootedModels();
        Model::unsetConnectionResolver();
        Model::unsetEventDispatcher();
        parent::tearDown();
    }

    public static function endedOwners(): iterable
    {
        yield 'unbound' => [null, MissingTenantContextException::class];
        yield 'new tenant' => [23, TenantMismatchException::class];
        yield 'new unit for the same tenant' => [17, LogicException::class];
    }

    #[DataProvider('endedOwners')]
    public function test_delayed_iteration_requires_its_originating_binding(?int $next, string $error): void
    {
        $this->db->expects(self::never())->method('cursor');
        $rows = ProbeModel::query()->cursor();
        $this->context->clear();
        if ($next !== null) { $this->context->bind($next); }
        $this->expectException($error);
        $rows->first();
    }

    public function test_scoped_base_builder_retains_its_applied_owner(): void
    {
        $this->db->expects(self::never())->method('cursor');
        $base = ProbeModel::query()->toBase();
        $this->context->clear();
        $this->context->bind(23);
        $this->expectException(TenantMismatchException::class);
        $base->cursor()->first();
    }

    public function test_stopping_between_rows_prevents_the_next_fetch_after_release(): void
    {
        $fetched = [];
        $this->db->expects(self::once())->method('cursor')->willReturnCallback(static function () use (&$fetched) {
            foreach ([3, 4] as $id) {
                $fetched[] = $id;
                yield (object) ['id' => $id, 'tenant_id' => 17];
            }
        });
        $iterator = ProbeModel::query()->cursor()->getIterator();
        self::assertSame(3, $iterator->current()->getKey());
        $this->context->clear();
        try {
            $iterator->next();
            self::fail('Expected the ended tenant unit to stop iteration.');
        } catch (MissingTenantContextException) {
            self::assertSame([3], $fetched);
        }
    }

    public function test_filtering_a_row_cannot_advance_the_connection_after_the_unit_ends(): void
    {
        $fetched = [];
        $this->db->expects(self::once())->method('cursor')->willReturnCallback(static function () use (&$fetched) {
            foreach ([3, 4] as $id) {
                $fetched[] = $id;
                yield (object) ['id' => $id, 'tenant_id' => 17];
            }
        });
        $query = ProbeModel::query();
        $query->getQuery()->afterQuery(function (): Collection {
            $this->context->clear();
            return new Collection();
        });
        try {
            $query->cursor()->all();
            self::fail('Expected the callback to end iteration.');
        } catch (MissingTenantContextException) {
            self::assertSame([3], $fetched);
        }
    }

    public function test_model_projection_cannot_publish_after_releasing_its_execution(): void
    {
        $this->db->expects(self::once())->method('cursor')->willReturnCallback(static function () {
            yield (object) ['id' => 3, 'tenant_id' => 17];
        });
        $query = ProbeModel::query()->afterQuery(function (Collection $models): Collection {
            self::assertInstanceOf(ProbeModel::class, $models->first());
            $this->context->clear();
            return $models;
        });
        $this->expectException(MissingTenantContextException::class);
        $query->cursor()->first();
    }

    public function test_projection_preserves_order_hydration_filtering_and_read_preference(): void
    {
        $sql = 'select "id", "tenant_id" from "e0_test"."probe_records" where "e0_test"."probe_records"."tenant_id" = ? order by "id" asc';
        $this->db->expects(self::once())->method('cursor')->with($sql, [17], false, [])
            ->willReturnCallback(static function () {
                foreach ([3, 4] as $id) { yield (object) ['id' => $id, 'tenant_id' => 17]; }
            });
        $query = ProbeModel::query()->select(['id', 'tenant_id'])->orderBy('id')->useWritePdo();
        $query->getQuery()->afterQuery(static fn (Collection $rows) => $rows->where('id', 4));
        $models = $query->cursor()->all();
        self::assertSame([1], array_keys($models));
        self::assertInstanceOf(ProbeModel::class, $models[1]);
        self::assertSame(4, $models[1]->getKey());
    }
}
