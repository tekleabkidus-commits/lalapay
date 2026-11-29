<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use App\Kernel\Tenancy\TenantScope;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\HasMany;
use Illuminate\Database\PostgresConnection;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

final class TenantSelectTest extends TestCase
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
        Model::clearBootedModels();
        Model::unsetConnectionResolver();
        Model::unsetEventDispatcher();
        parent::tearDown();
    }

    public static function reads(): iterable
    {
        yield ['get', []];
        yield ['first', []];
        yield ['count', []];
        yield ['sum', ['units']];
        yield ['pluck', ['id']];
        yield ['exists', []];
    }

    #[DataProvider('reads')]
    public function test_applied_projection_cannot_read_after_its_execution(string $method, array $args): void
    {
        $query = ProbeModel::query();
        $this->context->bind(17);
        $base = $query->toBase();
        $this->context->clear();
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        $base->{$method}(...$args);
    }

    #[DataProvider('reads')]
    public function test_before_query_callbacks_must_complete_in_the_admitted_execution(string $method, array $args): void
    {
        $this->context->bind(17);
        $query = ProbeModel::query();
        $query->getQuery()->beforeQuery(function (): void {
            $this->context->clear();
            $this->context->bind(23);
        });
        $this->db->expects(self::never())->method('select');
        $this->expectException(TenantMismatchException::class);
        $query->{$method}(...$args);
    }

    #[DataProvider('reads')]
    public function test_scoped_select_does_not_publish_a_connection_result_after_its_unit_ends(string $method, array $args): void
    {
        $this->context->bind(17);
        $this->db->expects(self::once())->method('select')->willReturnCallback(function (): array {
            $this->context->clear();
            return [(object) ['id' => 3, 'exists' => true, 'aggregate' => 4]];
        });
        $this->expectException(MissingTenantContextException::class);
        ProbeModel::query()->{$method}(...$args);
    }

    public function test_reapplying_model_scopes_cannot_replace_a_finished_binding(): void
    {
        $this->context->bind(17);
        $query = ProbeModel::query()->applyScopes();
        $this->context->clear();
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant execution unit has ended.');
        $query->get();
    }

    public static function transformedReads(): iterable
    {
        foreach (['get', 'pluck'] as $method) {
            yield 'base '.$method => [$method, true];
            yield 'model '.$method => [$method, false];
        }
    }

    #[DataProvider('transformedReads')]
    public function test_result_transform_cannot_return_across_executions(string $method, bool $useBase): void
    {
        $this->context->bind(17);
        $query = ProbeModel::query();
        if ($useBase) { $query = $query->toBase(); }
        $query->afterQuery(function ($result) {
            $this->context->clear();
            return $result;
        });
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3]]);
        $this->expectException(MissingTenantContextException::class);
        $query->{$method}(...($method === 'pluck' ? ['id'] : []));
    }

    public static function modelReads(): iterable
    {
        yield ['get', false];
        yield ['getModels', false];
        yield ['getModels', true];
    }

    #[DataProvider('modelReads')]
    public function test_model_hydration_applies_each_scope_once(string $method, bool $applyFirst): void
    {
        $calls = 0;
        $query = ProbeModel::query()->withGlobalScope('visible', function ($builder) use (&$calls): void {
            $calls++;
            $builder->where('visible', true);
        });
        $this->context->bind(17);
        if ($applyFirst) { $query = $query->applyScopes(); }
        $this->db->expects(self::once())->method('select')->willReturnCallback(static function ($sql, $bindings): array {
            self::assertSame(1, substr_count($sql, '"e0_test"."probe_records"."tenant_id" = ?'));
            self::assertSame([17, true], $bindings);
            return [(object) ['id' => 3, 'tenant_id' => 17]];
        });
        $models = $query->{$method}(['id', 'tenant_id']);
        self::assertSame(1, $calls);
        self::assertInstanceOf(ProbeModel::class, $models[0]);
        self::assertSame(3, $models[0]->getKey());
    }

    public function test_hydration_requires_an_applied_tenant_constraint(): void
    {
        $this->context->bind(17);
        $this->db->expects(self::never())->method('select');
        $this->expectException(LogicException::class);
        $this->expectExceptionMessage('Tenant model hydration requires an applied tenant scope.');
        ProbeModel::query()->withoutGlobalScope(TenantScope::class)->getModels();
    }

    public function test_changed_binding_during_hydration_prevents_starting_an_eager_relation_read(): void
    {
        $this->context->bind(17);
        EagerReadProbe::retrieved(function (): void {
            $this->context->clear();
            $this->context->bind(23);
        });
        $this->db->expects(self::once())->method('select')->willReturn([(object) ['id' => 3, 'tenant_id' => 17]]);
        $this->expectException(TenantMismatchException::class);
        EagerReadProbe::with('items')->get();
    }

    public function test_active_projection_preserves_native_options_and_transforms(): void
    {
        $query = ProbeModel::query()->where('id', 3)->useWritePdo();
        $this->context->bind(17);
        $query->afterQuery(static fn ($result) => $result->reverse()->values());
        $this->db->expects(self::once())->method('select')->willReturnCallback(static function ($sql, $bindings, $read, $fetch): array {
            self::assertStringContainsString('"e0_test"."probe_records"."tenant_id" = ?', $sql);
            self::assertSame([3, 17], $bindings);
            self::assertFalse($read);
            self::assertSame([], $fetch);
            return [(object) ['id' => 3], (object) ['id' => 4]];
        });
        self::assertSame([4, 3], $query->pluck('id')->all());
    }
}

final class EagerReadProbe extends ProbeModel
{
    public function items(): HasMany { return $this->hasMany(ProbeModel::class, 'parent_id'); }
}
