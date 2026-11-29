<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Closure;

/** Keep callback-based Eloquent and base-query chunks in a single tenant execution. */
trait ReadsTenantChunks
{
    abstract private function paginationQuery(): TenantQueryBuilder;

    private function guardPageCallback(callable $callback): Closure
    {
        $query = $this->paginationQuery();
        return static fn (...$args) => $query->duringPagination(static fn () => $callback(...$args));
    }

    final public function chunk($count, callable $callback)
    {
        return $this->paginationQuery()->duringPagination(
            fn () => parent::chunk($count, $this->guardPageCallback($callback))
        );
    }

    final public function orderedChunkById($count, callable $callback, $column = null, $alias = null, $descending = false)
    {
        return $this->paginationQuery()->duringPagination(
            fn () => parent::orderedChunkById($count, $this->guardPageCallback($callback), $column, $alias, $descending)
        );
    }

    // Laravel dispatches these operations through chunk() or orderedChunkById().
    // Their callbacks receive individual buffered rows within the owned page.
    final public function each(callable $callback, $count = 1000)
    {
        return parent::each($this->guardPageCallback($callback), $count);
    }

    final public function eachById(callable $callback, $count = 1000, $column = null, $alias = null)
    {
        return parent::eachById($this->guardPageCallback($callback), $count, $column, $alias);
    }

    final public function chunkMap(callable $callback, $count = 1000)
    {
        return parent::chunkMap($this->guardPageCallback($callback), $count);
    }
}
