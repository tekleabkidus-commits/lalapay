<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Scope;

/**
 * Resolve the current container scope on each query; never retain a prior unit's binding.
 * @implements Scope<Model>
 */
final class TenantScope implements Scope
{
    /** @param Builder<covariant Model> $builder */
    public function apply(Builder $builder, Model $model): void
    {
        $tenant = app(TenantContext::class)->current();
        $builder->where($model->qualifyColumn('tenant_id'), $tenant->value);
    }
}
