<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\{TenantContext, TenantMismatchException, TenantQueryBuilder, UnsupportedTenantMutationException};
use Illuminate\Database\{ConnectionResolver, PostgresConnection};
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Query\Expression;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

/** Actual Laravel SQL generation/pretend only: these tests never open a PDO connection. */
final class TenantMutationBoundaryTest extends TestCase
{
    private PostgresConnection $db;
    private int $pdoCalls = 0;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = new PostgresConnection(function (): never {
            ++$this->pdoCalls; throw new \LogicException('PDO execution is not authorized.');
        });
        $resolver = new ConnectionResolver(['pretend' => $this->db]); $resolver->setDefaultConnection('pretend');
        Model::setConnectionResolver($resolver); Model::setEventDispatcher($this->app['events']); Model::clearBootedModels();
    }

    protected function tearDown(): void
    {
        self::assertSame(0, $this->pdoCalls);
        Model::clearBootedModels(); Model::unsetConnectionResolver(); Model::unsetEventDispatcher(); parent::tearDown();
    }

    private function existing(int $tenant): MutationProbe
    {
        $model = new MutationProbe(); $model->setRawAttributes(['id' => 9, 'tenant_id' => $tenant, 'counter' => 0], true);
        $model->exists = true; return $model;
    }

    public function test_foreign_bulk_rows_and_tenant_reassignments_are_rejected_before_sql(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        $cases = [
            static fn () => MutationProbe::query()->insert(['tenant_id' => 18, 'counter' => 0]),
            static fn () => MutationProbe::query()->insert([['tenant_id' => 17], ['tenant_id' => 18]]),
            static fn () => MutationProbe::query()->insertOrIgnore(['tenant_id' => 18]),
            static fn () => MutationProbe::query()->insertOrIgnoreReturning(['tenant_id' => 18]),
            static fn () => MutationProbe::query()->insertGetId(['tenant_id' => 18]),
            static fn () => MutationProbe::query()->upsert([['tenant_id' => 18]], ['id']),
            static fn () => MutationProbe::query()->update(['tenant_id' => 18]),
            static fn () => MutationProbe::query()->increment('tenant_id'),
            static fn () => MutationProbe::query()->decrement('tenant_id'),
            static fn () => MutationProbe::query()->incrementEach(['tenant_id' => 1]),
            static fn () => MutationProbe::query()->decrementEach(['tenant_id' => 1]),
            static fn () => MutationProbe::query()->increment('counter', 1, ['tenant_id' => 18]),
            static fn () => MutationProbe::query()->decrementEach(['counter' => 1], ['tenant_id' => 18]),
            static fn () => MutationProbe::query()->touch('tenant_id'),
        ];
        foreach ($cases as $operation) { $this->assertDenied($operation, TenantMismatchException::class); }
        foreach ([17.0, true, '017', '17 ', new Expression('17')] as $value) {
            $this->assertDenied(static fn () => MutationProbe::query()->insert(['tenant_id' => $value]), TenantMismatchException::class);
            $this->assertDenied(static fn () => MutationProbe::query()->update(['tenant_id' => $value]), TenantMismatchException::class);
        }
    }

    public function test_foreign_instance_writes_including_eventless_and_transactional_variants_are_denied(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        foreach (['save','saveQuietly','saveOrFail','delete','deleteQuietly','deleteOrFail','forceDelete'] as $method) {
            $this->assertDenied(fn () => $this->existing(18)->{$method}(), TenantMismatchException::class);
        }
        foreach (['increment','decrement','incrementQuietly','decrementQuietly'] as $method) {
            $this->assertDenied(fn () => $this->existing(18)->{$method}('counter'), TenantMismatchException::class);
        }
        foreach (['incrementEach','decrementEach','incrementEachQuietly','decrementEachQuietly'] as $method) {
            $this->assertDenied(fn () => $this->existing(18)->{$method}(['counter' => 1]), TenantMismatchException::class);
        }
        $this->assertDenied(fn () => Model::withoutEvents(fn () => $this->existing(18)->save()), TenantMismatchException::class);
        $new = new MutationProbe(); $new->setRawAttributes(['tenant_id' => 18]);
        $this->assertDenied(fn () => $new->saveOrIgnore(), TenantMismatchException::class);
        $foreign = $this->existing(18); $foreign->setAttribute('tenant_id', 17);
        $this->assertDenied(fn () => $foreign->saveQuietly(), TenantMismatchException::class);
    }

    public function test_missing_context_blocks_every_sql_producing_mutation_family(): void
    {
        foreach ([
            static fn () => MutationProbe::query()->insert(['counter' => 1]),
            static fn () => MutationProbe::query()->insertOrIgnore(['counter' => 1]),
            static fn () => MutationProbe::query()->insertGetId(['counter' => 1]),
            static fn () => MutationProbe::query()->update(['counter' => 1]),
            static fn () => MutationProbe::query()->delete(),
            static fn () => MutationProbe::query()->forceDelete(),
            static fn () => MutationProbe::query()->increment('counter'),
            static fn () => MutationProbe::query()->upsert([['counter' => 1]], ['id']),
            static fn () => MutationProbe::query()->truncate(),
            fn () => $this->existing(17)->saveQuietly(),
            fn () => $this->existing(17)->increment('counter'),
        ] as $operation) { $this->assertDenied($operation, MissingTenantContextException::class); }
    }

    public function test_bulk_insert_fills_each_row_from_the_current_scope_and_rejects_later_context_reuse(): void
    {
        $context = $this->app->make(TenantContext::class);
        foreach ([17, 18] as $tenant) {
            $context->bind($tenant);
            $queries = $this->db->pretend(static fn () => MutationProbe::query()->insert([['counter' => 1], ['counter' => 2, 'tenant_id' => (string) $tenant]]));
            self::assertCount(1, $queries); self::assertSame([1, $tenant, 2, $tenant], $queries[0]['bindings']);
            self::assertStringContainsString('("counter", "tenant_id") values (1, '.$tenant.'), (2, '.$tenant.')', $queries[0]['query']);
            $context->clear();
        }
        $query = MutationProbe::query(); self::assertInstanceOf(TenantQueryBuilder::class, $query->getQuery());
        $this->assertDenied(static fn () => $query->insert(['counter' => 3]), MissingTenantContextException::class);
    }

    public function test_same_tenant_updates_deletes_and_counters_retain_a_grouped_tenant_predicate(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        foreach (['update','delete','increment','decrement','incrementEach','decrementEach'] as $method) {
            // The same owned base builder is used by Eloquent passthrough and model
            // internals, including newModelQuery/newQueryWithoutScopes writes.
            $query = MutationProbe::query()->getQuery()->where('id', 9)->orWhere('counter', 0);
            $arguments = match ($method) {
                'update' => [['counter' => 2]], 'delete' => [],
                'incrementEach','decrementEach' => [['counter' => 1]], default => ['counter', 1],
            };
            $queries = $this->db->pretend(static fn () => $query->{$method}(...$arguments));
            self::assertCount(1, $queries);
            self::assertMatchesRegularExpression('/where \(.+ or .+\) and "tenant_mutation_probe"\."tenant_id" = 17$/', $queries[0]['query']);
            self::assertSame(17, $queries[0]['bindings'][array_key_last($queries[0]['bindings'])]);
        }
        foreach (['save','saveQuietly','delete','deleteQuietly'] as $method) {
            $model = $this->existing(17); $model->counter = 2;
            $queries = $this->db->pretend(static fn () => $model->{$method}());
            self::assertCount(1, $queries); self::assertStringContainsString('"tenant_mutation_probe"."tenant_id" = 17', $queries[0]['query']);
            self::assertSame(17, $queries[0]['bindings'][array_key_last($queries[0]['bindings'])]);
        }
    }

    public function test_quiet_model_creation_fills_tenant_without_relying_on_events(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        $model = new MutationProbe(); $model->incrementing = false; $model->counter = 1;
        $queries = $this->db->pretend(static fn () => $model->saveQuietly());
        self::assertSame(17, $model->tenant_id); self::assertCount(1, $queries);
        self::assertSame([1, 17], $queries[0]['bindings']);
    }

    public function test_unowned_conflict_query_and_instance_atomic_forms_are_explicitly_unsupported(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        foreach ([
            static fn () => MutationProbe::query()->upsert([['tenant_id' => 17]], ['id']),
            static fn () => MutationProbe::query()->updateOrInsert(['id' => 9], ['counter' => 1]),
            static fn () => MutationProbe::query()->insertUsing(['counter'], static fn ($q) => $q->from('other')),
            static fn () => MutationProbe::query()->insertOrIgnoreUsing(['counter'], static fn ($q) => $q->from('other')),
            static fn () => MutationProbe::query()->updateFrom(['counter' => 1]),
            static fn () => MutationProbe::query()->truncate(),
            static fn () => MutationProbe::query()->from('tenant_mutation_probe as t')->update(['counter' => 1]),
            static fn () => MutationProbe::query()->join('other', 'other.id', '=', 'tenant_mutation_probe.id')->update(['counter' => 1]),
            static fn () => MutationProbe::query()->beforeQuery(static fn ($q) => $q->whereRaw('true'))->update(['counter' => 1]),
        ] as $operation) { $this->assertDenied($operation, UnsupportedTenantMutationException::class); }
        foreach (['increment','decrement','incrementQuietly','decrementQuietly'] as $method) {
            $this->assertDenied(fn () => $this->existing(17)->{$method}('counter'), UnsupportedTenantMutationException::class);
        }
        foreach (['incrementEach','decrementEach','incrementEachQuietly','decrementEachQuietly'] as $method) {
            $this->assertDenied(fn () => $this->existing(17)->{$method}(['counter' => 1]), UnsupportedTenantMutationException::class);
        }
    }

    /** @param class-string<\Throwable> $expected */
    private function assertDenied(callable $operation, string $expected): void
    {
        $denied = false;
        $queries = $this->db->pretend(function () use ($operation, $expected, &$denied): void {
            try { $operation(); } catch (\Throwable $error) { self::assertInstanceOf($expected, $error); $denied = true; }
        });
        self::assertTrue($denied, 'Mutation was not rejected'); self::assertSame([], $queries, 'Rejected mutation emitted SQL');
    }
}

final class MutationProbe extends ProbeModel
{
    protected $table = 'tenant_mutation_probe';
}
