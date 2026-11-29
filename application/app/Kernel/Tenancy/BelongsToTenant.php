<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use LogicException;

/**
 * @mixin Model
 * Model writers still require sanctioned repositories and source-owned tenant FKs.
 */
trait BelongsToTenant
{
    public function newEloquentBuilder($query)
    {
        // Match Laravel's attribute precedence, then validate the selected class before construction.
        $attribute = $this->resolveCustomBuilderClass();
        $builder = $attribute && is_subclass_of($attribute, Builder::class) ? $attribute : static::$builder;
        if ($builder === Builder::class) { $builder = TenantModelBuilder::class; }
        if (!is_a($builder, TenantModelBuilder::class, true)) {
            throw new LogicException('Tenant models require a tenant-aware Eloquent builder.');
        }
        return new $builder($query);
    }

    protected function newBaseQueryBuilder(): TenantQueryBuilder
    {
        $connection = $this->getConnection();
        return new TenantQueryBuilder($connection, $connection->getQueryGrammar(), $connection->getPostProcessor());
    }

    /**
     * Eloquent starts instance reloads and relationship aggregate projections at
     * this builder, before ordinary global scopes are registered.
     * @return \Illuminate\Database\Eloquent\Builder<static>
     */
    public function newModelQuery()
    {
        return parent::newModelQuery()->withGlobalScope(TenantScope::class, new TenantScope());
    }

    /** @param array<string,mixed> $options */
    public function save(array $options = [])
    {
        self::assertTenantOwnership($this, true);
        return parent::save($options);
    }

    /**
     * @param array<string,mixed> $options
     * @param array<string>|string|null $uniqueBy
     */
    public function saveOrIgnore(array $options = [], array|string|null $uniqueBy = null)
    {
        self::assertTenantOwnership($this, true);
        return parent::saveOrIgnore($options, $uniqueBy);
    }

    /** @param array<string,mixed> $options */
    public function saveOrFail(array $options = [])
    {
        self::assertTenantOwnership($this, true);
        return parent::saveOrFail($options);
    }

    public function delete()
    {
        self::assertTenantOwnership($this, false);
        return parent::delete();
    }

    public function deleteOrFail()
    {
        self::assertTenantOwnership($this, false);
        return parent::deleteOrFail();
    }

    /**
     * @param string $column
     * @param float|int $amount
     * @param array<string,mixed> $extra
     * @param string $method
     */
    protected function incrementOrDecrement($column, $amount, $extra, $method): never
    {
        self::assertTenantOwnership($this, false);
        throw new UnsupportedTenantMutationException();
    }

    /**
     * @param array<string,float|int> $columns
     * @param array<string,mixed> $extra
     */
    protected function incrementOrDecrementEach(array $columns, array $extra, string $method): never
    {
        self::assertTenantOwnership($this, false);
        throw new UnsupportedTenantMutationException();
    }

    protected static function bootBelongsToTenant(): void
    {
        static::addGlobalScope(new TenantScope());
        static::saving(static function (Model $model): void {
            self::assertTenantOwnership($model, true);
        });
        static::deleting(static function (Model $model): void {
            self::assertTenantOwnership($model, false);
        });
    }

    private static function assertTenantOwnership(Model $model, bool $allowFill): void
    {
        $bound = app(TenantContext::class)->current();
        $value = $model->getAttribute('tenant_id');
        if ($value === null && !$model->exists && $allowFill) {
            $model->setAttribute('tenant_id', $bound->value);
            return;
        }
        // Eloquent BIGINT values may arrive as canonical decimal strings. Do not
        // coerce floats, booleans, exponent/whitespace strings or arbitrary objects.
        if ($value !== $bound->value && $value !== (string) $bound->value) {
            throw new TenantMismatchException();
        }
        if ($model->exists) {
            $original = $model->getRawOriginal('tenant_id');
            if ($original !== $bound->value && $original !== (string) $bound->value) {
                throw new TenantMismatchException();
            }
        }
        $model->setAttribute('tenant_id', $bound->value);
    }
}
