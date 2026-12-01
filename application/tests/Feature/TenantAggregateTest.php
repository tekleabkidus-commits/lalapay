<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Database\PostgresConnection;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

final class TenantAggregateTest extends TestCase
{
    private PostgresConnection $db;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static function (): never { throw new \LogicException('No database I/O'); }])
            ->onlyMethods(['select'])->getMock();
        $resolver = new ConnectionResolver(['grammar-probe' => $this->db]);
        $resolver->setDefaultConnection('grammar-probe');
        Model::setConnectionResolver($resolver);
        Model::setEventDispatcher($this->app['events']);
    }

    protected function tearDown(): void
    {
        Model::clearBootedModels();
        Model::unsetConnectionResolver();
        Model::unsetEventDispatcher();
        parent::tearDown();
    }

    public function test_owned_model_count_scopes_both_reads_and_preserves_existing_attributes(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        $owner = $this->owned(41);
        $this->db->expects(self::once())->method('select')->willReturnCallback(
            function (string $sql, array $bindings): array {
                $this->assertScopedAggregate($sql, $bindings);
                self::assertStringContainsString('count(*)', $sql);
                return [(object) ['id' => 41, 'items_count' => 3]];
            });
        self::assertSame($owner, $owner->loadCount('items'));
        self::assertSame(3, $owner->getAttribute('items_count'));
        self::assertSame('unchanged', $owner->getAttribute('label'));
        self::assertFalse($owner->isDirty('items_count'));
    }

    public function test_owned_collection_aggregate_hydrates_by_key_in_one_scoped_query(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        $first = $this->owned(41);
        $second = $this->owned(42);
        $owners = $first->newCollection([$first, $second]);
        $this->db->expects(self::once())->method('select')->willReturnCallback(
            function (string $sql, array $bindings): array {
                $this->assertScopedAggregate($sql, $bindings);
                self::assertStringContainsString('sum("aggregate_item"."units")', $sql);
                return [(object) ['id' => 42, 'unit_total' => 8], (object) ['id' => 41, 'unit_total' => 5]];
            });
        self::assertSame($owners, $owners->loadSum('items as unit_total', 'units'));
        self::assertSame([5, 8], $owners->pluck('unit_total')->all());
        self::assertFalse($first->isDirty());
        self::assertFalse($second->isDirty());
    }

    public function test_aggregate_over_a_shared_reference_requires_its_parent_tenant_before_reading(): void
    {
        $this->db->expects(self::never())->method('select');
        $this->expectException(MissingTenantContextException::class);
        $this->owned(41)->loadExists('catalog');
    }

    public function test_ordinary_query_keeps_model_scopes_and_empty_collection_does_not_read(): void
    {
        $this->db->expects(self::never())->method('select');
        $model = new AggregateOwnerProbe();
        $empty = $model->newCollection();
        self::assertSame($empty, $empty->loadCount('items'));

        $query = $model->newQuery();
        $this->app->make(TenantContext::class)->bind(17);
        $sql = $query->toSql();
        self::assertSame(1, substr_count($sql, '"aggregate_owner"."tenant_id" = ?'));
        self::assertSame(1, substr_count($sql, '"visible_flag" = ?'));
        self::assertContains(17, $query->getBindings());
    }

    private function assertScopedAggregate(string $sql, array $bindings): void
    {
        self::assertSame(1, substr_count($sql, '"aggregate_owner"."tenant_id" = ?'));
        self::assertSame(1, substr_count($sql, '"aggregate_item"."tenant_id" = ?'));
        self::assertSame([17, 17], $bindings);
        // Laravel's native aggregate loads intentionally omit other parent scopes.
        self::assertStringNotContainsString('visible_flag', $sql);
    }

    private function owned(int $id): AggregateOwnerProbe
    {
        $model = new AggregateOwnerProbe();
        $model->setRawAttributes(['id' => $id, 'tenant_id' => 17, 'label' => 'unchanged'], true);
        $model->exists = true;
        return $model;
    }
}

final class AggregateOwnerProbe extends ProbeModel
{
    protected $table = 'aggregate_owner';

    protected static function booted(): void
    {
        static::addGlobalScope('visible', static fn (Builder $query) => $query->where('visible_flag', true));
    }

    public function items(): HasMany { return $this->hasMany(AggregateItemProbe::class, 'owner_id'); }
    public function catalog(): BelongsTo { return $this->belongsTo(SharedCatalogProbe::class, 'catalog_id'); }
}

final class AggregateItemProbe extends ProbeModel
{
    protected $table = 'aggregate_item';
}

final class SharedCatalogProbe extends Model
{
    protected $table = 'aggregate_catalog';
}
