<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use Tests\Support\Foundation\ProbeModel;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Tenancy\TenantMismatchException;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\PostgresConnection;
use Tests\TestCase;

final class TenantContextTest extends TestCase
{
    protected function tearDown(): void
    {
        Model::clearBootedModels();
        Model::unsetConnectionResolver();
        Model::unsetEventDispatcher();
        parent::tearDown();
    }

    public function test_binding_is_once_per_scoped_execution_and_clear_is_explicit(): void
    {
        $context = $this->app->make(TenantContext::class);
        self::assertSame($context, $this->app->make(TenantContext::class));
        self::assertNull($context->currentOrNull());
        $tenant = $context->bind(17);
        self::assertSame($tenant, $context->current());
        foreach ([17, 18] as $replacement) {
            try { $context->bind($replacement); self::fail('Rebind was accepted'); }
            catch (\LogicException) { self::assertSame(17, $context->current()->value); }
        }
        $context->clear();
        self::assertSame(18, $context->bind(18)->value);
        $this->app->forgetScopedInstances();
        $next = $this->app->make(TenantContext::class);
        self::assertNotSame($context, $next);
        self::assertNull($next->currentOrNull());
    }

    public function test_missing_context_throws_instead_of_returning_an_empty_or_unscoped_result(): void
    {
        $this->expectException(MissingTenantContextException::class);
        $this->app->make(TenantContext::class)->current();
    }

    public function test_scoped_operation_clears_success_and_throwable_but_not_an_existing_outer_binding(): void
    {
        $context = $this->app->make(TenantContext::class);
        self::assertSame(17, $context->run(17, static fn (TenantId $id): int => $id->value));
        self::assertNull($context->currentOrNull());
        try { $context->run(18, static function (): never { throw new \Error('Synthetic failure'); }); }
        catch (\Error $error) { self::assertSame('Synthetic failure', $error->getMessage()); }
        self::assertNull($context->currentOrNull());
        $context->bind(19);
        try { $context->run(20, static fn (): bool => true); self::fail('Nested rebind accepted'); }
        catch (\LogicException) { self::assertSame(19, $context->current()->value); }
    }

    public function test_invalid_identity_does_not_bind_and_context_cannot_be_serialized(): void
    {
        $context = $this->app->make(TenantContext::class);
        foreach ([0, -1] as $value) {
            try { $context->bind($value); self::fail('Invalid ID accepted'); }
            catch (\InvalidArgumentException) { self::assertNull($context->currentOrNull()); }
        }
        $context->bind(17);
        foreach ([static fn () => serialize($context), static fn () => json_encode($context, JSON_THROW_ON_ERROR)] as $encode) {
            try { $encode(); self::fail('Execution context serialized'); }
            catch (\LogicException) { self::assertSame(17, $context->current()->value); }
        }
        $context->assertMatches(TenantId::fromInt(17));
        $this->expectException(TenantMismatchException::class);
        $context->assertMatches(TenantId::fromInt(18));
    }

    public function test_actual_eloquent_scope_compiles_predicates_without_opening_any_database(): void
    {
        $this->installNoIoConnection();
        $context = $this->app->make(TenantContext::class);
        try { (new TenantModelProbe())->newQuery()->toSql(); self::fail('Unbound query compiled'); }
        catch (MissingTenantContextException) { self::assertTrue(true); }
        foreach ([17, 18] as $id) {
            $context->bind($id);
            $query = (new TenantModelProbe())->newQuery()->where('probe_ref', 'synthetic');
            self::assertStringContainsString('"tenant_model_probe"."tenant_id" = ?', $query->toSql());
            self::assertSame(['synthetic', $id], $query->getBindings());
            $context->clear();
        }
        $context->bind(19);
        $this->app->forgetScopedInstances();
        $this->expectException(MissingTenantContextException::class);
        (new TenantModelProbe())->newQuery()->toSql();
    }

    public function test_model_saving_and_deleting_events_validate_current_and_original_ownership(): void
    {
        $this->installNoIoConnection();
        $context = $this->app->make(TenantContext::class);
        $model = new TenantModelProbe();
        try { $model->validateWrite('saving'); self::fail('Unbound model write accepted'); }
        catch (MissingTenantContextException) { self::assertTrue(true); }
        $context->bind(17);
        $model->validateWrite('saving');
        self::assertSame(17, $model->getAttribute('tenant_id'));
        foreach ([18, '018', 17.0, true, '17 ', null] as $foreign) {
            foreach (['saving', 'deleting'] as $event) {
                $existing = new TenantModelProbe();
                $existing->setRawAttributes(['id' => 9, 'tenant_id' => 17], true);
                $existing->exists = true;
                $existing->setAttribute('tenant_id', $foreign);
                try { $existing->validateWrite($event); self::fail('Foreign/malformed tenant write accepted'); }
                catch (TenantMismatchException) { self::assertTrue(true); }
            }
        }
        $foreignOriginal = new TenantModelProbe();
        $foreignOriginal->setRawAttributes(['id' => 10, 'tenant_id' => 18], true);
        $foreignOriginal->exists = true;
        $foreignOriginal->setAttribute('tenant_id', 17);
        $this->expectException(TenantMismatchException::class);
        $foreignOriginal->validateWrite('saving');
    }

    private function installNoIoConnection(): void
    {
        // Actual PostgreSQL grammar compilation only. Any PDO access fails immediately.
        $connection = new PostgresConnection(static function (): never { throw new \LogicException('No database operation is authorized'); });
        $resolver = new ConnectionResolver(['grammar-only' => $connection]);
        $resolver->setDefaultConnection('grammar-only');
        TenantModelProbe::setConnectionResolver($resolver);
        TenantModelProbe::setEventDispatcher($this->app['events']);
        TenantModelProbe::clearBootedModels();
    }
}

final class TenantModelProbe extends ProbeModel
{
    protected $table = 'tenant_model_probe';
    public $timestamps = false;
    public function validateWrite(string $event): void { $this->fireModelEvent($event); }
}
