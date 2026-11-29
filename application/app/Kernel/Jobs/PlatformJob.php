<?php

declare(strict_types=1);

namespace App\Kernel\Jobs;

use App\Kernel\Tenancy\TenantAwareJob;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Contracts\Queue\ShouldQueueAfterCommit;
use InvalidArgumentException;
use Throwable;

/** Tenant-scoped commands from an owning producer. Queue configuration and dispatch remain owner decisions. */
abstract readonly class PlatformJob implements ShouldQueueAfterCommit
{
    protected const int SCHEMA_VERSION = 0;

    /** @var array<array-key, string> Map each owner-declared identifier to int or string. */
    protected const array IDENTIFIER_TYPES = [];

    public int $tenantId;

    /** @var array<string, int|string> */
    public array $identifiers;

    /** @param array<array-key, mixed> $identifiers */
    final public function __construct(int $tenantId, array $identifiers = [])
    {
        if (static::SCHEMA_VERSION < 1 || count($identifiers) !== count(static::IDENTIFIER_TYPES)) {
            throw new InvalidArgumentException('Invalid tenant job payload.');
        }
        $captured = [];
        foreach ($identifiers as $name => $value) {
            $type = static::IDENTIFIER_TYPES[$name] ?? null;
            if (! is_string($name) || $name === '' || $name === 'tenant_id' || $name === 'schema_version' ||
                ! match ($type) { 'int' => is_int($value), 'string' => is_string($value), default => false }) {
                throw new InvalidArgumentException('Invalid tenant job identifier.');
            }
            // An input array can hold references to a producer's changing cursor.
            $captured[$name] = $value;
        }
        $this->tenantId = TenantId::fromInt($tenantId)->value;
        /** @var array<string, int|string> $captured */
        $this->identifiers = $captured;
    }

    /** @return array<string, int|string> */
    final public function __serialize(): array
    {
        return ['tenant_id' => $this->tenantId, 'schema_version' => static::SCHEMA_VERSION, ...$this->identifiers];
    }

    /** @param array<string, mixed> $payload */
    final public function __unserialize(array $payload): void
    {
        if (! is_int($payload['tenant_id'] ?? null) || ($payload['schema_version'] ?? null) !== static::SCHEMA_VERSION) {
            throw new InvalidArgumentException('Invalid tenant job envelope.');
        }
        $tenantId = $payload['tenant_id'];
        unset($payload['tenant_id'], $payload['schema_version']);
        $this->__construct($tenantId, $payload);
    }

    /** Laravel invokes terminal failure callbacks on a fresh command outside its middleware. */
    final public function failed(?Throwable $exception): void
    {
        if ($this instanceof HandlesTenantJobFailure) {
            app(TenantContext::class)->run($this->tenantId, function () use ($exception): void {
                $this->handleTenantFailure($exception);
            });
        }
    }

    /** @return list<class-string<TenantAwareJob>> */
    final public function middleware(): array
    {
        return [TenantAwareJob::class];
    }
}
