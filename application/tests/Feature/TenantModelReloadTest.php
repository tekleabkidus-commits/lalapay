<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Database\ConnectionResolver;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\ModelNotFoundException;
use Illuminate\Database\PostgresConnection;
use PHPUnit\Framework\Attributes\DataProvider;
use Tests\Support\Foundation\ProbeModel;
use Tests\TestCase;

final class TenantModelReloadTest extends TestCase
{
    private PostgresConnection $db;

    protected function setUp(): void
    {
        parent::setUp();
        $this->db = $this->getMockBuilder(PostgresConnection::class)
            ->setConstructorArgs([static function (): never { throw new \LogicException('No database I/O'); }])
            ->onlyMethods(['select', 'update'])->getMock();
        $resolver = new ConnectionResolver(['local-probe' => $this->db]);
        $resolver->setDefaultConnection('local-probe');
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

    public static function reloadMethods(): array
    {
        return [['fresh'], ['refresh'], ['refreshForUpdate']];
    }

    #[DataProvider('reloadMethods')]
    public function test_owned_reload_uses_current_tenant_and_original_key_on_primary(string $method): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        $model = $this->existing();
        $model->setAttribute('id', 99);
        $sql = 'select * from "e0_test"."probe_records" where "id" = ? and "e0_test"."probe_records"."tenant_id" = ? limit 1';
        if ($method === 'refreshForUpdate') { $sql .= ' for update'; }
        $this->db->expects(self::once())->method('select')->with($sql, [41, 17], false, [])
            ->willReturn([(object) ['id' => 41, 'tenant_id' => 17, 'observed' => 'new']]);

        $result = $model->{$method}();
        self::assertSame(41, $result->getKey());
        self::assertSame('new', $result->getAttribute('observed'));
        if ($method === 'fresh') {
            self::assertNotSame($model, $result);
            self::assertSame(99, $model->getKey());
        } else {
            self::assertSame($model, $result);
            self::assertFalse($model->isDirty());
        }
    }

    #[DataProvider('reloadMethods')]
    public function test_persisted_reload_requires_context_before_reading(string $method): void
    {
        $this->db->expects(self::never())->method('select');
        $this->expectException(MissingTenantContextException::class);
        $this->existing()->{$method}();
    }

    public function test_new_and_missing_models_keep_framework_reload_semantics(): void
    {
        $model = new ReloadProbe();
        self::assertNull($model->fresh());
        self::assertSame($model, $model->refresh());
        self::assertSame($model, $model->refreshForUpdate());

        $this->app->make(TenantContext::class)->bind(17);
        $this->db->expects(self::exactly(2))->method('select')->willReturn([]);
        $existing = $this->existing();
        self::assertNull($existing->fresh());
        $this->expectException(ModelNotFoundException::class);
        $existing->refresh();
    }

    public function test_after_save_reloads_only_the_selected_attributes_from_the_owned_row(): void
    {
        $this->app->make(TenantContext::class)->bind(17);
        $model = $this->existing();
        $model->setAttribute('label', 'revised');
        $this->db->expects(self::once())->method('update')->willReturn(1);
        $this->db->expects(self::once())->method('select')
            ->with('select "observed" from "e0_test"."probe_records" where "id" = ? and "e0_test"."probe_records"."tenant_id" = ? limit 1',
                [41, 17], false, [])
            ->willReturn([(object) ['observed' => 'new']]);
        self::assertTrue($model->save());
        self::assertSame('new', $model->getAttribute('observed'));
        self::assertSame('revised', $model->getAttribute('label'));
    }

    private function existing(): ReloadProbe
    {
        $model = new ReloadProbe();
        $model->setRawAttributes(['id' => 41, 'tenant_id' => 17, 'observed' => 'old'], true);
        $model->exists = true;
        return $model;
    }
}

final class ReloadProbe extends ProbeModel
{
    protected array $refreshes = ['observed'];
}
