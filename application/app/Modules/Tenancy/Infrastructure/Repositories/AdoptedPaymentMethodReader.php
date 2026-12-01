<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Tenancy\Domain\Models\AdoptedPaymentMethod;
use Illuminate\Database\Connection;
use UnexpectedValueException;

final readonly class AdoptedPaymentMethodReader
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

    private function flag(mixed $value): bool
    {
        return match ($value) {
            true, 1, '1' => true,
            false, 0, '0' => false,
            default => throw new UnexpectedValueException('Invalid payment method configuration flag.'),
        };
    }
}
