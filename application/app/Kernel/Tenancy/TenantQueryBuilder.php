<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Illuminate\Database\Query\Builder;
use Illuminate\Support\Collection;
use Illuminate\Support\LazyCollection;
use LogicException;

/** Tenant ownership for deferred row reads and Eloquent mutations. */
final class TenantQueryBuilder extends Builder
{
    use ReadsTenantChunks;

    private ?TenantId $readOwner = null;
    private ?TenantId $paginationOwner = null;

    /**
     * Laravel can skip reads, retrieve successive chunks or count and fetch on separate clones.
     * Keep their common execution separate from the predicate applied by TenantScope.
     * @template TResult
     * @param \Closure(): TResult $paginate
     * @return TResult
     */
    public function duringPagination(\Closure $paginate): mixed
    {
        $this->assertReadOwner();
        $previous = $this->paginationOwner;
        $this->paginationOwner = app(TenantContext::class)->current();
        try {
            $result = $paginate();
            $this->assertReadOwner();
            return $result;
        } finally {
            $this->paginationOwner = $previous;
        }
    }

    private function paginationQuery(): self
    {
        // toBase() has applied the model scope. getQuery() alone has no tenant predicate.
        if (!$this->hasTenantConstraint()) {
            app(TenantContext::class)->current();
            throw new LogicException('Tenant chunk reads require an applied model scope.');
        }
        return $this;
    }

    public function newQuery(): self
    {
        $query = new self($this->connection, $this->grammar, $this->processor);
        // A grouped pagination count wraps the scoped SQL in a fresh aggregate query.
        $query->paginationOwner = $this->paginationOwner;
        return $query;
    }

    public function getCountForPagination($columns = ['*'])
    {
        if ($this->paginationOwner !== null && !$this->hasTenantConstraint()) {
            throw new LogicException('Tenant pagination count requires an applied tenant scope.');
        }
        return parent::getCountForPagination($columns);
    }

    public function constrainToTenant(string $column, TenantId $tenant): void
    {
        $this->assertReadOwner();
        $this->where($column, $tenant->value);
        $this->readOwner = $tenant;
    }

    public function hasTenantConstraint(): bool { return $this->readOwner !== null; }

    private function assertReadOwner(): void
    {
        if ($this->paginationOwner !== null) {
            app(TenantContext::class)->assertBinding($this->paginationOwner);
        }
        if ($this->readOwner !== null) {
            app(TenantContext::class)->assertBinding($this->readOwner);
        }
    }

    /** @return array<mixed> */
    protected function runSelect()
    {
        $this->assertReadOwner();
        return $this->selectRows($this->toSql(), $this->fetchUsing);
    }

    public function exists()
    {
        $this->assertReadOwner();
        $this->applyBeforeQueryCallbacks();
        $rows = $this->selectRows($this->grammar->compileExists($this), []);
        return isset($rows[0]) && (bool) ((array) $rows[0])['exists'];
    }

    /**
     * SQL compilation can run user-supplied before-query callbacks.
     * @param array<mixed> $fetch
     * @return array<mixed>
     */
    private function selectRows(string $sql, array $fetch): array
    {
        $this->assertReadOwner();
        $rows = $this->connection->select($sql, $this->getBindings(), !$this->useWritePdo, $fetch);
        $this->assertReadOwner();
        return $rows;
    }

    public function applyAfterQueryCallbacks($result)
    {
        $this->assertReadOwner();
        $result = parent::applyAfterQueryCallbacks($result);
        $this->assertReadOwner();
        return $result;
    }

    /** @return LazyCollection<int, \stdClass> */
    public function cursor(): LazyCollection
    {
        // Eloquent applies TenantScope before handing the lazy cursor to its caller.
        // Keep the binding that supplied the SQL predicate until iteration finishes.
        $owner = $this->readOwner ?? throw new LogicException('Tenant cursor requires an applied model scope.');
        app(TenantContext::class)->assertBinding($owner);
        $this->columns ??= ['*'];
        $rows = new TenantCursor(function () use ($owner) {
            $sql = $this->toSql();
            // A before-query callback can run during SQL compilation.
            app(TenantContext::class)->assertBinding($owner);
            yield from $this->connection->cursor($sql, $this->getBindings(), !$this->useWritePdo, $this->fetchUsing);
        });
        return $rows->map(fn ($row) => $this->applyAfterQueryCallbacks(new Collection([$row]))->first())
            ->reject(static fn ($row) => $row === null);
    }

    /** @param array<array-key,mixed> $values */
    public function insert(array $values)
    {
        return parent::insert($this->insertRows($values));
    }

    /** @param array<array-key,mixed> $values */
    public function insertOrIgnore(array $values)
    {
        return parent::insertOrIgnore($this->insertRows($values));
    }

    /**
     * @param array<array-key,mixed> $values
     * @param non-empty-array<non-empty-string> $returning
     * @param non-empty-array<non-empty-string>|non-empty-string|null $uniqueBy
     * @return \Illuminate\Support\Collection<int,\stdClass>
     */
    public function insertOrIgnoreReturning(array $values, array $returning = ['*'], array|string|null $uniqueBy = null)
    {
        return parent::insertOrIgnoreReturning($this->insertRows($values), $returning, $uniqueBy);
    }

    /**
     * @param array<array-key,mixed> $values
     * @param string|null $sequence
     */
    public function insertGetId(array $values, $sequence = null)
    {
        $rows = $this->insertRows($values);
        if (count($rows) !== 1) { throw new UnsupportedTenantMutationException(); }
        return parent::insertGetId($rows[0], $sequence);
    }

    /** @param array<string,mixed> $values */
    public function update(array $values)
    {
        $this->validateColumns($values, false);
        $this->scopeMutation();
        return parent::update($values);
    }

    /** @param mixed $id */
    public function delete($id = null)
    {
        $this->scopeMutation();
        return parent::delete($id);
    }

    /**
     * @param array<array-key,mixed> $values
     * @param array<string>|string $uniqueBy
     * @param array<array-key,mixed>|null $update
     */
    public function upsert(array $values, $uniqueBy, $update = null): never
    {
        // Reject foreign inputs first. A global conflict key could otherwise update
        // another tenant, so even locally valid upserts need an owned implementation.
        $this->insertRows($values);
        throw new UnsupportedTenantMutationException();
    }

    /** @param array<string,mixed> $values */
    public function updateFrom(array $values): never { $this->unsupported(); }

    /**
     * @param array<string,mixed> $attributes
     * @param array<string,mixed>|callable $values
     */
    public function updateOrInsert(array $attributes, array|callable $values = []): never { $this->unsupported(); }

    /**
     * @param array<string> $columns
     * @param mixed $query
     */
    public function insertUsing(array $columns, $query): never { $this->unsupported(); }

    /**
     * @param array<string> $columns
     * @param mixed $query
     */
    public function insertOrIgnoreUsing(array $columns, $query): never { $this->unsupported(); }

    public function truncate(): never { $this->unsupported(); }

    private function unsupported(): never
    {
        app(TenantContext::class)->current();
        throw new UnsupportedTenantMutationException();
    }

    /**
     * @param array<array-key,mixed> $values
     * @return list<array<string,mixed>>
     */
    private function insertRows(array $values): array
    {
        $this->validateTarget();
        if ($values === []) { return []; }
        $rows = array_is_list($values) ? $values : [$values];
        $result = [];
        foreach ($rows as $row) {
            if (!is_array($row)) { throw new UnsupportedTenantMutationException(); }
            $result[] = $this->validateColumns($row, true);
        }
        return $result;
    }

    /**
     * @param array<array-key,mixed> $values
     * @return array<string,mixed>
     */
    private function validateColumns(array $values, bool $fill): array
    {
        $tenant = app(TenantContext::class)->current();
        $result = [];
        foreach ($values as $column => $value) {
            if (!is_string($column) || preg_match('/\A[a-z_][a-z0-9_]*\z/D', $column) !== 1) {
                throw new UnsupportedTenantMutationException();
            }
            if ($column === 'tenant_id' && $value !== $tenant->value && $value !== (string) $tenant->value
                && !($fill && $value === null)) {
                throw new TenantMismatchException();
            }
            $result[$column] = $value;
        }
        if ($fill) { $result['tenant_id'] = $tenant->value; }
        return $result;
    }

    private function validateTarget(): string
    {
        app(TenantContext::class)->current();
        if (!is_string($this->from) || preg_match('/\A[a-z_][a-z0-9_]*(?:\.[a-z_][a-z0-9_]*)?\z/D', $this->from) !== 1
            || $this->joins || $this->unions || $this->beforeQueryCallbacks) {
            throw new UnsupportedTenantMutationException();
        }
        return $this->from;
    }

    private function scopeMutation(): void
    {
        $table = $this->validateTarget();
        // Group the entire prior predicate so an OR cannot escape the added AND.
        $nested = $this->forNestedWhere();
        $nested->wheres = $this->wheres;
        $nested->setBindings($this->getRawBindings()['where'], 'where');
        $this->wheres = [];
        $this->setBindings([], 'where');
        $this->addNestedWhereQuery($nested);
        $this->where($table.'.tenant_id', app(TenantContext::class)->current()->value);
    }
}
