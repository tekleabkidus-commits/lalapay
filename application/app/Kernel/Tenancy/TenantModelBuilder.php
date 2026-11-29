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
    final public function lazy($chunkSize = 1000)
    {
        return new TenantCursor(parent::lazy($chunkSize));
    }

    final public function lazyById($chunkSize = 1000, $column = null, $alias = null)
    {
        return new TenantCursor(parent::orderedLazyById($chunkSize, $column, $alias));
    }

    final public function lazyByIdDesc($chunkSize = 1000, $column = null, $alias = null)
    {
        return new TenantCursor(parent::orderedLazyById($chunkSize, $column, $alias, \SortDirection::Descending));
    }
}
