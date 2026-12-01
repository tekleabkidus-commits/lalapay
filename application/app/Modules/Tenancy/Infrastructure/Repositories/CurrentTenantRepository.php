<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Tenancy\Domain\Models\TenantProfile;
use App\Modules\Tenancy\Domain\ValueObjects\TenantStatus;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

final readonly class CurrentTenantRepository
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function current(): ?TenantProfile
    {
        $tenant = $this->context->current();
        $row = $this->connection->selectOne(
            'SELECT public_ref, name, status, operating_currency FROM public.tenants WHERE id = ?',
            [$tenant->value],
            false,
        );
        $this->context->assertBinding($tenant);

        return $row === null ? null : new TenantProfile(
            $tenant, $row->public_ref, $row->name, TenantStatus::from($row->status), $row->operating_currency,
        );
    }

    /** Parse for the bound tenant. The calling operation owns the amount's sign and its authorization. */
    public function moneyFromWire(mixed $wire): Money
    {
        $tenant = $this->context->current();
        $row = $this->connection->selectOne(<<<'SQL'
            SELECT c.code, c.minor_units
            FROM public.tenants t
            JOIN public.currencies c ON c.code = t.operating_currency
            WHERE t.id = ? AND c.enabled = TRUE
            SQL, [$tenant->value], false);
        $this->context->assertBinding($tenant);

        $currency = $row === null ? null : Currency::tryFrom($row->code);
        if ($currency === null || !$currency->isEnabled()
            || !in_array($row->minor_units, [$currency->minorUnits(), (string) $currency->minorUnits()], true)) {
            throw new UnexpectedValueException('Tenant operating currency is unavailable for money use.');
        }

        $money = Money::fromWire($wire);
        if ($money->currency() !== $currency) {
            throw new InvalidArgumentException('Amount must use the tenant operating currency.');
        }

        return $money;
    }
}
