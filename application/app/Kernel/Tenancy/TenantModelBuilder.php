<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Closure;
use Illuminate\Database\Eloquent\Builder;
use Illuminate\Database\Eloquent\Model;

/**
 * @template TModel of Model
 * @extends Builder<TModel>
 */
class TenantModelBuilder extends Builder
{
    /** @param string|array<mixed> $columns */
    final public function get($columns = ['*'])
    {
        return $this->readInCurrentExecution(fn () => parent::get($columns));
    }

    /** @param string|array<mixed> $columns */
    final public function getModels($columns = ['*'])
    {
        return $this->readInCurrentExecution(function () use ($columns) {
            // get() already applied scopes; Laravel's public getModels() can also be called directly.
            $builder = $this->hasTenantConstraint() ? $this : $this->applyScopes();
            return $builder->hydrateScopedModels($columns);
        });
    }

    private function hasTenantConstraint(): bool
    {
        $query = $this->getQuery();
        return $query instanceof TenantQueryBuilder && $query->hasTenantConstraint();
    }

    /**
     * @param string|array<mixed> $columns
     * @return array<int, TModel>
     */
    private function hydrateScopedModels($columns): array
    {
        if (!$this->hasTenantConstraint()) {
            throw new \LogicException('Tenant model hydration requires an applied tenant scope.');
        }
        return parent::getModels($columns);
    }

    /** @param string|array<mixed> $columns */
    final public function paginate($perPage = null, $columns = ['*'], $pageName = 'page', $page = null, $total = null)
    {
        $query = $this->paginationQuery();
        $perPage = $this->guardPaginationCallback($query, $perPage);
        $total = $this->guardPaginationCallback($query, $total);
        return $query->duringPagination(fn () => parent::paginate($perPage, $columns, $pageName, $page, $total));
    }

    /** @param string|array<mixed> $columns */
    final public function simplePaginate($perPage = null, $columns = ['*'], $pageName = 'page', $page = null)
    {
        return $this->paginationQuery()->duringPagination(
            fn () => parent::simplePaginate($perPage, $columns, $pageName, $page)
        );
    }

    /** @param string|array<mixed> $columns */
    final public function cursorPaginate($perPage = null, $columns = ['*'], $cursorName = 'cursor', $cursor = null)
    {
        return $this->paginationQuery()->duringPagination(
            fn () => parent::cursorPaginate($perPage, $columns, $cursorName, $cursor)
        );
    }

    /**
     * @param \Illuminate\Support\Collection<int, TModel> $items
     * @param array<string, mixed> $options
     * @return \Illuminate\Pagination\LengthAwarePaginator<int, TModel>
     */
    protected function paginator($items, $total, $perPage, $currentPage, $options)
    {
        // The path resolver runs after get() and before Laravel calls its paginator factory.
        return $this->paginationQuery()->duringPagination(
            fn () => parent::paginator($items, $total, $perPage, $currentPage, $options)
        );
    }

    /**
     * @param \Illuminate\Support\Collection<int, TModel> $items
     * @param array<string, mixed> $options
     * @return \Illuminate\Pagination\Paginator<int, TModel>
     */
    protected function simplePaginator($items, $perPage, $currentPage, $options)
    {
        return $this->paginationQuery()->duringPagination(
            fn () => parent::simplePaginator($items, $perPage, $currentPage, $options)
        );
    }

    /**
     * @param \Illuminate\Support\Collection<int, TModel> $items
     * @param array<string, mixed> $options
     * @return \Illuminate\Pagination\CursorPaginator<int, TModel>
     */
    protected function cursorPaginator($items, $perPage, $cursor, $options)
    {
        return $this->paginationQuery()->duringPagination(
            fn () => parent::cursorPaginator($items, $perPage, $cursor, $options)
        );
    }

    private function paginationQuery(): TenantQueryBuilder
    {
        $query = $this->getQuery();
        if (!$query instanceof TenantQueryBuilder) {
            throw new \LogicException('Tenant pagination requires a tenant-aware query.');
        }
        return $query;
    }

    private function guardPaginationCallback(TenantQueryBuilder $query, mixed $option): mixed
    {
        if (!$option instanceof Closure) { return $option; }
        return static fn (...$args) => $query->duringPagination(static fn () => $option(...$args));
    }

    final public function pluck($column, $key = null)
    {
        return $this->readInCurrentExecution(fn () => parent::pluck($column, $key));
    }

    /**
     * @template TResult
     * @param callable(): TResult $read
     * @return TResult
     */
    private function readInCurrentExecution(callable $read): mixed
    {
        $owner = app(TenantContext::class)->current();
        $result = $read();
        app(TenantContext::class)->assertBinding($owner);
        return $result;
    }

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
