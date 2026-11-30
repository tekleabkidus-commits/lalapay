<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use App\Kernel\Tenancy\TenantModelBuilder;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Attributes\UseEloquentBuilder;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\PostgresConnection;
use InvalidArgumentException;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

final class TenantLazyPagesTest extends TestCase
{
    private PostgresConnection $db;
    private TenantContext $context;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static fn () => throw new LogicException('No database I/O')])
            ->onlyMethods(['select'])->getMock();
        $resolver = new ConnectionResolver(['page-fixture' => $this->db]);
        $resolver->setDefaultConnection('page-fixture');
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

    public static function incompatibleSelections(): iterable
    {
        yield 'attribute' => [IncompatibleAttributeProbe::class];
        yield 'property' => [IncompatiblePropertyProbe::class];
    }

    #[DataProvider('incompatibleSelections')]
    public function test_unadapted_custom_builder_cannot_read_a_tenant_model(string $model): void
    {
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant models require a tenant-aware Eloquent builder.');
        $model::query();
    }

    public function test_compatible_custom_builder_keeps_its_methods_and_guards_its_pages(): void
    {
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3, 'tenant_id' => 17]]);
        $query = CompatibleAttributeProbe::query()->forRecord(3);
        self::assertInstanceOf(AdaptedPageBuilder::class, $query);
        self::assertSame(3, $query->first()->getKey());
        $rows = $query->lazyById();
        $this->context->clear();
        $this->expectException(MissingTenantContextException::class);
        $rows->first();
    }

    public static function paginators(): iterable
    {
        foreach (['lazy', 'lazyById', 'lazyByIdDesc'] as $method) { yield $method => [$method]; }
    }

    #[DataProvider('paginators')]
    public function test_native_size_validation_and_missing_binding_precede_page_reads(string $method): void
    {
        $this->db->expects(self::never())->method('select');
        $this->context->clear();
        $query = ProbeModel::query();
        try {
            $query->{$method}(0);
            self::fail('Expected invalid chunk size to be rejected.');
        } catch (InvalidArgumentException $error) {
            self::assertSame('The chunk size should be at least 1', $error->getMessage());
        }
        $this->expectException(MissingTenantContextException::class);
        $query->{$method}(1);
    }

    #[DataProvider('paginators')]
    public function test_delayed_first_page_cannot_switch_to_another_tenant(string $method): void
    {
        $this->db->expects(self::never())->method('select');
        $rows = ProbeModel::query()->{$method}(2);
        $this->context->clear();
        $this->context->bind(23);
        $this->expectException(TenantMismatchException::class);
        $rows->first();
    }

    #[DataProvider('paginators')]
    public function test_next_page_requires_the_same_execution_binding(string $method): void
    {
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3]]);
        $iterator = ProbeModel::query()->{$method}(1)->getIterator();
        self::assertSame(3, $iterator->current()->getKey());
        $this->context->clear();
        $this->context->bind(17);
        $this->expectException(LogicException::class);
        $iterator->next();
    }

    #[DataProvider('paginators')]
    public function test_remaining_rows_in_buffered_page_stay_with_the_original_tenant(string $method): void
    {
        $this->db->expects(self::once())->method('select')
            ->willReturn([(object) ['id' => 3], (object) ['id' => 4]]);
        $iterator = ProbeModel::query()->{$method}(2)->getIterator();
        self::assertSame(3, $iterator->current()->getKey());
        $this->context->clear();
        $this->context->bind(23);
        $this->expectException(TenantMismatchException::class);
        $iterator->next();
    }

    #[DataProvider('paginators')]
    public function test_owned_pages_preserve_offsets_limits_keys_order_and_aliases(string $method): void
    {
        $observed = [];
        $this->db->expects(self::exactly(2))->method('select')
            ->willReturnCallback(static function ($sql, $bindings, $readPdo) use (&$observed, $method) {
                $observed[] = [$sql, $bindings, $readPdo];
                $keys = $method === 'lazyByIdDesc' ? [[7, 6], [5]] : [[5, 6], [7]];
                return array_map(static fn ($id) => (object) ['record_key' => $id, 'tenant_id' => 17],
                    $keys[count($observed) - 1]);
            });
        $query = ProbeModel::query()->select(['id as record_key', 'tenant_id'])->useWritePdo()->offset(2)->limit(3);
        $rows = $method === 'lazy' ? $query->lazy(2) : $query->{$method}(2, 'id', 'record_key');
        $models = $rows->all();
        self::assertSame([0, 1, 2], array_keys($models));
        self::assertContainsOnlyInstancesOf(ProbeModel::class, $models);
        self::assertSame($method === 'lazyByIdDesc' ? [7, 6, 5] : [5, 6, 7], array_column($models, 'record_key'));
        self::assertStringContainsString('limit 2 offset 2', $observed[0][0]);
        self::assertSame([17], $observed[0][1]);
        self::assertFalse($observed[0][2]);
        self::assertFalse($observed[1][2]);
        if ($method === 'lazy') {
            self::assertStringContainsString('limit 1 offset 4', $observed[1][0]);
            self::assertSame([17], $observed[1][1]);
        } else {
            self::assertStringContainsString($method === 'lazyByIdDesc' ? '"id" < ?' : '"id" > ?', $observed[1][0]);
            self::assertSame([6, 17], $observed[1][1]);
            self::assertStringContainsString('limit 1', $observed[1][0]);
        }
    }
}

final class UnadaptedPageBuilder extends Builder {}

#[UseEloquentBuilder(UnadaptedPageBuilder::class)]
final class IncompatibleAttributeProbe extends ProbeModel {}

class IncompatiblePropertyProbe extends ProbeModel
{
    protected static string $builder = UnadaptedPageBuilder::class;
}

final class AdaptedPageBuilder extends TenantModelBuilder
{
    public function forRecord(int $id): static { return $this->whereKey($id); }
}

// The native attribute takes precedence over the inherited static builder property.
#[UseEloquentBuilder(AdaptedPageBuilder::class)]
final class CompatibleAttributeProbe extends IncompatiblePropertyProbe {}
