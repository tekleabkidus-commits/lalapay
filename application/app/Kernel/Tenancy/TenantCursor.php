<?php

declare(strict_types=1);

namespace App\Kernel\Tenancy;

use Illuminate\Support\LazyCollection;
use Traversable;

/**
 * Laravel creates a new static collection at each lazy hydration/filter step.
 * Check the binding on either side of each yield, including model projection.
 *
 * @template TKey of array-key
 * @template-covariant TValue
 * @extends LazyCollection<TKey, TValue>
 */
final class TenantCursor extends LazyCollection
{
    private readonly TenantId $owner;

    public function __construct($source = null)
    {
        $this->owner = app(TenantContext::class)->current();
        parent::__construct($source);
    }

    public function getIterator(): Traversable
    {
        app(TenantContext::class)->assertBinding($this->owner);
        foreach (parent::getIterator() as $key => $value) {
            app(TenantContext::class)->assertBinding($this->owner);
            yield $key => $value;
            app(TenantContext::class)->assertBinding($this->owner);
        }
    }
}
