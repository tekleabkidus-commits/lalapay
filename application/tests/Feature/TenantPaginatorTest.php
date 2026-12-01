<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use App\Kernel\Tenancy\TenantScope;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Pagination\Cursor;
use Illuminate\Pagination\CursorPaginator;
use Illuminate\Pagination\LengthAwarePaginator;
use Illuminate\Pagination\PaginationState;
use Illuminate\Pagination\Paginator;
use Illuminate\Database\PostgresConnection;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

final class TenantPaginatorTest extends TestCase
{
    private TenantContext $context;
    private PostgresConnection $db;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static function (): never { throw new LogicException('No database I/O'); }])
            ->onlyMethods(['select'])->getMock();
        $resolver = new ConnectionResolver(['probe' => $this->db]);
        $resolver->setDefaultConnection('probe');
        Model::setConnectionResolver($resolver);
        Model::setEventDispatcher($this->app['events']);
        $this->context = $this->app->make(TenantContext::class);
    }

    protected function tearDown(): void
    {
        PaginationState::resolveUsing($this->app);
        Model::clearBootedModels();
        Model::unsetConnectionResolver();
        Model::unsetEventDispatcher();
        parent::tearDown();
    }

    public function test_supplied_zero_cannot_return_an_empty_page_without_a_tenant(): void
    {
        $this->db->expects(self::never())->method('select');
        $this->expectException(MissingTenantContextException::class);
        ProbeModel::query()->paginate(total: 0);
    }

    public function test_supplied_zero_cannot_return_an_empty_page_for_a_retired_builder(): void
    {
        $this->context->bind(17);
        $scoped = ProbeModel::query()->applyScopes();
        $this->context->clear();
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        $scoped->paginate(total: 0);
    }

    public function test_computed_total_and_page_read_share_the_original_execution(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['aggregate' => 7]]);
        $this->expectException(TenantMismatchException::class);
        ProbeModel::query()->paginate(function (int $total): int {
            self::assertSame(7, $total);
            $this->context->clear();
            $this->context->bind(23);
            return 2;
        });
    }

    public function test_pagination_count_requires_the_model_tenant_scope_before_select(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant pagination count requires an applied tenant scope.');
        ProbeModel::query()->withoutGlobalScope(TenantScope::class)->paginate();
    }

    public function test_page_resolution_cannot_move_the_count_to_another_execution(): void
    {
        $this->context->bind(17);
        Paginator::currentPageResolver(function (): int {
            $this->context->clear();
            $this->context->bind(17);
            return 1;
        });
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        ProbeModel::query()->paginate();
    }

    public function test_total_callback_is_withheld_if_page_resolution_ends_the_execution(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        Paginator::currentPageResolver(function (): int {
            $this->context->clear();
            return 1;
        });
        $this->expectException(MissingTenantContextException::class);
        ProbeModel::query()->paginate(total: static fn () => self::fail('Total callback must be withheld.'));
    }

    public function test_size_callback_is_withheld_if_total_resolution_ends_the_execution(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(MissingTenantContextException::class);
        ProbeModel::query()->paginate(static fn () => self::fail('Size callback must be withheld.'), total: function (): int {
            $this->context->clear();
            return 0;
        });
    }

    public function test_grouped_count_requires_ownership_after_the_inner_query_compiles(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $query = ProbeModel::query()->groupBy('status');
        $query->getQuery()->beforeQuery(fn () => $this->context->clear());
        $this->expectException(MissingTenantContextException::class);
        $query->paginate();
    }

    public function test_completed_page_requires_the_original_binding_when_resolving_its_path(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 5]]);
        Paginator::currentPathResolver(function (): string {
            $this->context->clear();
            $this->context->bind(17);
            return '/records';
        });
        $this->app->bind(LengthAwarePaginator::class, static fn () => self::fail('Paginator factory must be withheld.'));
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        ProbeModel::query()->paginate(total: 1);
    }

    public function test_native_count_page_links_columns_and_models_are_preserved(): void
    {
        $query = ProbeModel::query()->where('status', 'open')->orderBy('id');
        $this->context->bind(17);
        $sql = [];
        $this->db->expects(self::exactly(2))->method('select')
            ->willReturnCallback(static function ($statement, $bindings) use (&$sql): array {
                self::assertSame(['open', 17], $bindings);
                $sql[] = $statement;
                return count($sql) === 1 ? [(object) ['aggregate' => 5]] : [(object) ['id' => 8]];
            });
        Paginator::currentPathResolver(static fn () => '/records');
        $page = $query->paginate(2, ['id'], 'records_page', 2);
        self::assertStringContainsString('count(*) as "aggregate"', $sql[0]);
        self::assertStringContainsString('select "id"', $sql[1]);
        self::assertStringContainsString('order by "id" asc limit 2 offset 2', $sql[1]);
        self::assertSame([5, 2, 2], [$page->total(), $page->currentPage(), $page->perPage()]);
        self::assertSame('/records?records_page=3', $page->nextPageUrl());
        self::assertInstanceOf(ProbeModel::class, $page->items()[0]);
        self::assertSame(8, $page->items()[0]->getKey());
    }

    public function test_simple_page_uses_one_scoped_offset_read_and_keeps_native_links(): void
    {
        $this->context->bind(17);
        Paginator::currentPageResolver(static fn (string $name): int => $name === 'records_page' ? 2 : 1);
        Paginator::currentPathResolver(static fn () => '/records');
        $this->db->expects(self::once())->method('select')->willReturnCallback(
            static function ($sql, $bindings): array {
                self::assertSame(['open', 17], $bindings);
                self::assertStringContainsString('select "id"', $sql);
                self::assertStringContainsString('order by "id" asc limit 3 offset 2', $sql);
                return [(object) ['id' => 3], (object) ['id' => 4], (object) ['id' => 5]];
            }
        );
        $page = ProbeModel::query()->where('status', 'open')->orderBy('id')
            ->simplePaginate(2, ['id'], 'records_page');
        self::assertSame([3, 4], $page->getCollection()->modelKeys());
        self::assertSame('/records?records_page=1', $page->previousPageUrl());
        self::assertSame('/records?records_page=3', $page->nextPageUrl());
    }

    public function test_cursor_page_uses_one_scoped_keyset_read_and_keeps_native_cursors(): void
    {
        $this->context->bind(17);
        CursorPaginator::currentCursorResolver(static function (string $name): Cursor {
            self::assertSame('records_cursor', $name);
            return new Cursor(['id' => 2]);
        });
        Paginator::currentPathResolver(static fn () => '/records');
        $this->db->expects(self::once())->method('select')->willReturnCallback(
            static function ($sql, $bindings): array {
                self::assertSame([2, 17], $bindings);
                self::assertStringContainsString('select "id"', $sql);
                self::assertStringContainsString('"id" > ?', $sql);
                self::assertStringContainsString('order by "id" asc limit 3', $sql);
                return [(object) ['id' => 3], (object) ['id' => 4], (object) ['id' => 5]];
            }
        );
        $page = ProbeModel::query()->orderBy('id')->cursorPaginate(2, ['id'], 'records_cursor');
        self::assertSame([3, 4], $page->getCollection()->modelKeys());
        self::assertSame(3, $page->previousCursor()->parameter('id'));
        self::assertSame(4, $page->nextCursor()->parameter('id'));
        self::assertSame('/records?records_cursor='.$page->nextCursor()->encode(), $page->nextPageUrl());
    }

    public static function countFreePaginators(): array
    {
        return [
            'offset' => ['simplePaginate', Paginator::class],
            'cursor' => ['cursorPaginate', CursorPaginator::class],
        ];
    }

    #[DataProvider('countFreePaginators')]
    public function test_count_free_pagination_requires_context_at_entry(string $method, string $factory): void
    {
        $positionResolver = $factory === Paginator::class ? 'currentPageResolver' : 'currentCursorResolver';
        $factory::$positionResolver(static fn () => self::fail('Expected context before resolving a position.'));
        $this->db->expects(self::never())->method('select');
        $this->expectException(MissingTenantContextException::class);
        ProbeModel::query()->orderBy('id')->$method(2);
    }

    #[DataProvider('countFreePaginators')]
    public function test_position_resolution_and_read_share_an_execution_and_release_the_builder(string $method, string $factory): void
    {
        $this->context->bind(17);
        $query = ProbeModel::query()->orderBy('id');
        $positionResolver = $factory === Paginator::class ? 'currentPageResolver' : 'currentCursorResolver';
        $factory::$positionResolver(function () use ($factory) {
            $this->context->clear();
            $this->context->bind(17);
            return $factory === Paginator::class ? 1 : null;
        });
        // Only the later, independently started operation may reach the connection.
        $this->db->expects(self::once())->method('select')->willReturnCallback(
            static function ($sql, $bindings): array {
                self::assertSame([23], $bindings);
                return [];
            }
        );
        try {
            $query->$method(2);
            self::fail('Expected the ended execution to stop before the read.');
        } catch (LogicException $e) {
            self::assertSame('Tenant execution unit has ended.', $e->getMessage());
        }
        PaginationState::resolveUsing($this->app);
        $this->context->clear();
        $this->context->bind(23);
        self::assertSame([], $query->$method(2)->items());
    }

    #[DataProvider('countFreePaginators')]
    public function test_count_free_page_stays_in_its_execution_until_construction(string $method, string $factory): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturn([]);
        Paginator::currentPathResolver(function (): string {
            $this->context->clear();
            $this->context->bind(17);
            return '/records';
        });
        $this->app->bind($factory, static fn () => self::fail('The completed execution no longer owns this page.'));
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        ProbeModel::query()->orderBy('id')->$method(2);
    }

    public function test_empty_supplied_total_shares_native_callbacks_and_releases_builder_after_error(): void
    {
        $this->context->bind(17);
        $query = ProbeModel::query();
        $failure = new LogicException('synthetic callback');
        $this->db->expects(self::never())->method('select');
        try {
            $query->paginate(total: static fn () => throw $failure);
            self::fail('Expected callback failure.');
        } catch (LogicException $caught) {
            self::assertSame($failure, $caught);
        }
        $this->context->clear();
        $this->context->bind(23);
        $page = $query->paginate(static function (int $total): int {
            self::assertSame(0, $total);
            return 3;
        }, total: static fn () => 0);
        self::assertSame([0, 3, []], [$page->total(), $page->perPage(), $page->items()]);
    }
}
