<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Tenancy\Domain\Models\AdoptedPaymentMethod;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Application\Contracts\DepositMethodRead;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;
use UnexpectedValueException;

final readonly class AdoptedPaymentMethodReader implements DepositMethodRead
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function find(int $tenantMethodId): ?AdoptedPaymentMethod
    {
        $tenant = $this->context->current();
        $rows = $this->connection->select(<<<'SQL'
            SELECT c.code, m.deposit_enabled, m.withdrawal_enabled, m.maintenance
            FROM public.tenant_payment_methods m
            JOIN public.payment_methods_catalog c ON c.id = m.catalog_id
            WHERE m.tenant_id = ? AND m.id = ?
            SQL, [$tenant->value, $tenantMethodId], false);
        $this->context->assertBinding($tenant);
        if ($rows === []) {
            return null;
        }
        $row = $rows[0];
        if ($tenantMethodId < 1 || count($rows) !== 1 || !is_string($row->code) || trim($row->code) === '') {
            throw new UnexpectedValueException('Invalid adopted payment method.');
        }

        return new AdoptedPaymentMethod(
            $tenant, $tenantMethodId, $row->code, $this->flag($row->deposit_enabled),
            $this->flag($row->withdrawal_enabled), $this->flag($row->maintenance),
        );
    }

    public function enabledForDeposit(Connection $primary, TenantId $tenant, int $tenantMethodId): bool
    {
        $this->context->assertBinding($tenant);
        if ($primary !== $this->connection || $tenantMethodId < 1) {
            return false;
        }
        $method = $this->find($tenantMethodId);
        return $method !== null && $method->depositEnabled && !$method->maintenance;
    }

    /** Compare required catalog identities with the tenant's persisted adoption skeleton on the caller's snapshot. */
    public function seedState(Connection $primary, TenantId $tenant, ?TenantSeedIntent $intent): SeedObservation
    {
        $this->context->assertBinding($tenant);
        if ($primary !== $this->connection) {
            throw new \LogicException('Method adoption requires the current primary snapshot.');
        }
        $rows = $primary->select(<<<'SQL'
            SELECT m.id, m.catalog_id, c.code, m.deposit_enabled, m.withdrawal_enabled, m.maintenance
            FROM public.tenant_payment_methods m LEFT JOIN public.payment_methods_catalog c ON c.id = m.catalog_id
            WHERE m.tenant_id = ?
            SQL, [$tenant->value], false);
        $this->context->assertBinding($tenant);
        $codes = $ids = $storedChoices = [];
        foreach ($rows as $row) {
            if ($row->code === null || isset($ids[$row->id]) || isset($codes[$row->code])) {
                return SeedObservation::Inconsistent;
            }
            if (!is_string($row->code) || trim($row->code) === '' || filter_var($row->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false) {
                return SeedObservation::Malformed;
            }
            try {
                $storedChoices[$row->code] = [
                    'deposit_enabled' => $this->flag($row->deposit_enabled), 'withdrawal_enabled' => $this->flag($row->withdrawal_enabled),
                    'maintenance' => $this->flag($row->maintenance),
                ];
            } catch (UnexpectedValueException) {
                return SeedObservation::Malformed;
            }
            $codes[$row->code] = true;
            $ids[$row->id] = true;
        }
        $expected = $intent?->belongsTo($tenant) ? $intent->methodCodes : null;
        if ($intent?->belongsTo($tenant) && $intent->methodChoices !== null && $rows !== []) {
            if (count($intent->methodChoices) !== count($storedChoices)) {
                return SeedObservation::Incomplete;
            }
            foreach ($intent->methodChoices as $code => $flags) {
                $stored = $storedChoices[$code] ?? [];
                ksort($flags);
                ksort($stored);
                if ($flags !== $stored) {
                    return SeedObservation::Incomplete;
                }
            }
        }
        if ($expected === null || $expected === []) {
            return SeedObservation::Unverified;
        }
        if ($codes === []) {
            return SeedObservation::Absent;
        }
        return array_diff($expected, array_keys($codes)) === [] ? SeedObservation::Verified : SeedObservation::Incomplete;
    }

    private function flag(mixed $value): bool
    {
        return match ($value) {
            true, 1, '1' => true,
            false, 0, '0' => false,
            default => throw new UnexpectedValueException('Invalid payment method configuration flag.'),
        };
    }
}
