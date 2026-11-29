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

final class TenantChunkTest extends TestCase
{
    private PostgresConnection $db;
    private TenantContext $context;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static fn () => throw new LogicException('No database I/O')])
            ->onlyMethods(['select'])->getMock();
        $resolver = new ConnectionResolver(['chunk-fixture' => $this->db]);
        $resolver->setDefaultConnection('chunk-fixture');
        Model::setConnectionResolver($resolver);
        Model::setEventDispatcher($this->app['events']);
        $this->context = $this->app->make(TenantContext::class);
    }

    protected function tearDown(): void
    {
        Model::clearBootedModels();
        Model::unsetConnectionResolver();
        Model::unsetEventDispatcher();
        parent::tearDown();
    }

    public static function chunks(): iterable
    {
        foreach (['chunk', 'chunkById', 'chunkByIdDesc'] as $method) {
            yield $method.' models' => [$method, false];
            yield $method.' base rows' => [$method, true];
        }
    }

    public static function itemReaders(): iterable
    {
        foreach (['each', 'eachById', 'chunkMap'] as $method) {
            yield $method.' models' => [$method, false];
            yield $method.' base rows' => [$method, true];
        }
    }

    #[DataProvider('chunks')]
    public function test_zero_limit_requires_the_binding_before_any_callback(string $method, bool $base): void
    {
        $this->context->bind(17);
        $model = ProbeModel::query()->orderBy('id')->limit(0);
        $query = $base ? $model->toBase() : $model;
        $this->context->clear();
        $this->db->expects(self::never())->method('select');
        $this->expectException(MissingTenantContextException::class);
        $query->{$method}(2, static fn () => self::fail('Unexpected page'));
    }

    #[DataProvider('chunks')]
    public function test_native_page_numbers_limits_aliases_and_order_are_preserved(string $method, bool $base): void
    {
        $this->context->bind(17);
        $reads = [];
        $this->db->expects(self::exactly(2))->method('select')
            ->willReturnCallback(static function ($sql, $bindings) use (&$reads, $method) {
                $reads[] = [$sql, $bindings];
                $keys = $method === 'chunkByIdDesc' ? [[7, 6], [5]] : [[5, 6], [7]];
                return array_map(static fn ($id) => (object) ['row_id' => $id], $keys[count($reads) - 1]);
            });
        $model = ProbeModel::query()->select('id as row_id')->orderBy('id')->offset(2)->limit(3);
        $query = $base ? $model->toBase() : $model;
        $pages = [];
        $collect = static function (Collection $models, int $page) use (&$pages, $base): void {
            self::assertContainsOnlyInstancesOf($base ? \stdClass::class : ProbeModel::class, $models);
            $pages[$page] = $models->pluck('row_id')->all();
        };
        $finished = $method === 'chunk' ? $query->chunk(2, $collect) : $query->{$method}(2, $collect, 'id', 'row_id');
        self::assertTrue($finished);
        self::assertSame($method === 'chunkByIdDesc' ? [1 => [7, 6], 2 => [5]] : [1 => [5, 6], 2 => [7]], $pages);
        self::assertStringContainsString('limit 2 offset 2', $reads[0][0]);
        self::assertSame([17], $reads[0][1]);
        self::assertStringContainsString('limit 1', $reads[1][0]);
        if ($method === 'chunk') {
            self::assertStringContainsString('offset 4', $reads[1][0]);
            self::assertSame([17], $reads[1][1]);
        } else {
            self::assertStringContainsString($method === 'chunkByIdDesc' ? '"id" < ?' : '"id" > ?', $reads[1][0]);
            self::assertSame($base ? [17, 6] : [6, 17], $reads[1][1]);
        }
    }

    #[DataProvider('chunks')]
    public function test_callback_cannot_resume_the_read_after_execution_ends(string $method, bool $base): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3]]);
        $this->expectException(TenantMismatchException::class);
        $model = ProbeModel::query()->orderBy('id');
        $query = $base ? $model->toBase() : $model;
        $query->{$method}(1, function (): void {
            $this->context->clear();
            $this->context->bind(23);
        });
    }

    #[DataProvider('itemReaders')]
    public function test_buffered_item_callbacks_stop_when_execution_ends(string $method, bool $base): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3], (object) ['id' => 4]]);
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        $model = ProbeModel::query()->orderBy('id');
        $query = $base ? $model->toBase() : $model;
        $query->{$method}(function ($row): int {
            self::assertSame(3, $row->id);
            $this->context->clear();
            $this->context->bind(17);
            return $row->id;
        }, 2);
    }

    public function test_base_chunks_require_an_applied_scope_before_a_read(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant chunk reads require an applied model scope.');
        ProbeModel::query()->getQuery()->chunkById(1, static fn () => self::fail('Unexpected page'));
    }

    public function test_final_base_page_cannot_return_false_after_its_binding_is_cleared(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3]]);
        $this->expectException(MissingTenantContextException::class);
        ProbeModel::query()->toBase()->chunkById(2, function (): bool {
            $this->context->clear();
            return false;
        });
    }

    public function test_cloning_an_ordered_chunk_keeps_its_original_binding(): void
    {
        $this->context->bind(17);
        $query = ProbeModel::query()->onClone(function (): void {
            $this->context->clear();
            $this->context->bind(23);
        });
        $this->db->expects(self::never())->method('select');
        $this->expectException(TenantMismatchException::class);
        $query->orderedChunkById(2, static fn () => self::fail('Unexpected page'));
    }

    public function test_callback_exception_is_preserved_and_an_independent_read_can_reuse_the_builder(): void
    {
        $query = ProbeModel::query();
        $this->context->bind(17);
        $failure = new LogicException('Caller stopped processing');
        $this->db->expects(self::exactly(2))->method('select')->willReturn([(object) ['id' => 3]]);
        try {
            $query->chunk(1, static fn () => throw $failure);
            self::fail('Expected caller exception');
        } catch (LogicException $caught) {
            self::assertSame($failure, $caught);
        }
        $this->context->clear();
        $this->context->bind(23);
        self::assertTrue($query->chunk(2, static fn () => true));
    }

    public function test_early_exit_checks_binding_and_releases_the_builder_for_reuse(): void
    {
        $query = ProbeModel::query();
        $this->context->bind(17);
        $bindings = [];
        $this->db->expects(self::exactly(2))->method('select')
            ->willReturnCallback(static function ($sql, $parameters) use (&$bindings) {
                $bindings[] = $parameters;
                return [(object) ['id' => 3]];
            });
        try {
            $query->chunkById(1, function (): bool {
                $this->context->clear();
                return false;
            });
            self::fail('Expected binding check before early exit');
        } catch (MissingTenantContextException) {
            $this->context->bind(23);
        }
        self::assertFalse($query->eachById(static fn (ProbeModel $model, int $index) => $index !== 0, 1));
        self::assertSame([[17], [23]], $bindings);
    }

    public function test_chunk_map_preserves_false_and_other_mapped_values(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3], (object) ['id' => 4]]);
        $mapped = ProbeModel::query()->chunkMap(static fn (ProbeModel $model) => $model->getKey() === 3 ? false : 4, 3);
        self::assertSame([false, 4], $mapped->all());
    }
}
