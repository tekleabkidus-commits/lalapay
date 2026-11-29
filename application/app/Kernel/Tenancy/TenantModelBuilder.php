<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;

/**
 * @template TModel of Model
 * @extends Builder<TModel>
 */
class TenantModelBuilder extends Builder
{
    public function lazy($chunkSize = 1000)
    {
        return new TenantCursor(parent::lazy($chunkSize));
    }

    /** @return TenantCursor<int, TModel> */
    protected function orderedLazyById($chunkSize = 1000, $column = null, $alias = null, $descending = false)
    {
        // Laravel routes both ascending and descending keyset pagination here.
        return new TenantCursor(parent::orderedLazyById($chunkSize, $column, $alias, $descending));
    }
}
