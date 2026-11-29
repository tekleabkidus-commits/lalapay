<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Scope;

/**
 * Resolve the current tenant when applying the model scope.
 * @implements Scope<Model>
 */
final class TenantScope implements Scope
{
    /** @param Builder<covariant Model> $builder */
    public function apply(Builder $builder, Model $model): void
    {
        $tenant = app(TenantContext::class)->current();
        $column = $model->qualifyColumn('tenant_id');
        $query = $builder->getQuery();
        if ($query instanceof TenantQueryBuilder) {
            $query->constrainToTenant($column, $tenant);
        } else {
            $builder->where($column, $tenant->value);
        }
    }
}
