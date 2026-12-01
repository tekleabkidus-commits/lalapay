<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Deposits\Application\Contracts\DepositDailyUsage;
use App\Modules\Deposits\Application\Contracts\DepositDailyUsageSource;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Original assignment-day contribution from domains/24 §5; customization deltas have a separate owner. */
final readonly class DepositDailyUsageReader implements DepositDailyUsageSource
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function read(int $agentId, string $capDay, int $maximumRows): DepositDailyUsage
    {
        return $this->readOnPrimary($this->connection, $this->context->current(), $agentId, $capDay, $maximumRows);
    }

    public function readOnPrimary(Connection $primary, TenantId $tenant, int $agentId, string $capDay, int $maximumRows): DepositDailyUsage
    {
        $this->context->assertBinding($tenant);
        $label = DateTimeImmutable::createFromFormat('!Y-m-d', $capDay, new DateTimeZone('UTC'));
        if ($agentId < 1 || !$label || $label->format('Y-m-d') !== $capDay || $maximumRows < 1 || $maximumRows > 10_000) {
            throw new InvalidArgumentException('Invalid deposit cap observation scope.');
        }
        $rows = $primary->select(<<<'SQL'
            SELECT a.deposit_id, CAST(d.requested_amount AS TEXT) AS requested_amount,
                   CAST(d.confirmed_amount AS TEXT) AS confirmed_amount, d.currency, d.status, d.customization_type
            FROM public.deposit_assignments a
            LEFT JOIN public.deposit_requests d ON d.tenant_id = a.tenant_id AND d.id = a.deposit_id
            WHERE a.tenant_id = ? AND a.agent_id = ? AND a.cap_day = ?
            LIMIT ?
            SQL, [$tenant->value, $agentId, $capDay, $maximumRows + 1], false);
        $this->context->assertBinding($tenant);
        if (count($rows) > $maximumRows) {
            throw new UnexpectedValueException('Deposit cap history exceeds the observation budget.');
        }
        $total = Money::ofMinor(0, Currency::ETB);
        $seen = [];
        foreach ($rows as $row) {
            if ((!is_int($row->deposit_id) && !is_string($row->deposit_id)) || isset($seen[$row->deposit_id])
                || $row->currency !== Currency::ETB->value || !is_string($row->requested_amount)
                || !in_array($row->status, ['AGENT_ASSIGNED', 'AWAITING_PAYMENT', 'EXPIRED', 'PAYMENT_SUBMITTED',
                    'PAYMENT_NOT_FOUND', 'PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING', 'FAILED_PROVIDER', 'CONFIRMED'], true)
                || !in_array($row->customization_type, ['NONE', 'DOWNWARD', 'UPWARD'], true)) {
                throw new UnexpectedValueException('Malformed or missing deposit assignment source.');
            }
            $seen[$row->deposit_id] = true;
            $requested = Money::of($row->requested_amount, Currency::ETB);
            if (!$requested->isPositive()) {
                throw new UnexpectedValueException('Invalid requested deposit amount.');
            }
            $accepted = in_array($row->status, ['PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING', 'FAILED_PROVIDER', 'CONFIRMED'], true);
            $retained = $requested;
            if ($accepted) {
                if (!is_string($row->confirmed_amount)) {
                    throw new UnexpectedValueException('Accepted deposit requires an exact confirmed amount.');
                }
                $confirmed = Money::of($row->confirmed_amount, Currency::ETB);
                $expectedDirection = match ($row->customization_type) {
                    'NONE' => 0,
                    'DOWNWARD' => -1,
                    'UPWARD' => 1,
                };
                if (!$confirmed->isPositive() || $confirmed->compareTo($requested) !== $expectedDirection) {
                    throw new UnexpectedValueException('Confirmed deposit amount conflicts with its customization type.');
                }
                if ($expectedDirection < 0) {
                    $retained = $confirmed;
                }
            } elseif ($row->confirmed_amount !== null || $row->customization_type !== 'NONE') {
                throw new UnexpectedValueException('Unaccepted deposit has a confirmation amount or customization.');
            }
            if (!in_array($row->status, ['EXPIRED', 'PAYMENT_NOT_FOUND', 'FAILED_PROVIDER'], true)) {
                $total = $total->add($retained);
            }
        }

        return new DepositDailyUsage($tenant, $agentId, $capDay, $total, count($rows));
    }

    /** @return list<int> */
    public function acceptedUpwardIds(Connection $primary, TenantId $tenant, int $agentId, int $maximumRows): array
    {
        $this->context->assertBinding($tenant);
        if ($agentId < 1 || $maximumRows < 1 || $maximumRows > 10_000) {
            throw new InvalidArgumentException('Invalid upward deposit inventory scope.');
        }
        $rows = $primary->select(<<<'SQL'
            SELECT d.id
            FROM public.deposit_requests d
            JOIN public.deposit_assignments a ON a.tenant_id = d.tenant_id AND a.deposit_id = d.id
            WHERE d.tenant_id = ? AND a.agent_id = ? AND d.customization_type = 'UPWARD'
              AND d.status IN ('PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING', 'FAILED_PROVIDER', 'CONFIRMED')
            LIMIT ?
            SQL, [$tenant->value, $agentId, $maximumRows + 1], false);
        $this->context->assertBinding($tenant);
        if (count($rows) > $maximumRows) {
            throw new UnexpectedValueException('Deposit confirmation inventory exceeds the observation budget.');
        }

        $ids = [];
        foreach ($rows as $row) {
            $id = filter_var($row->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
            if ($id === false || isset($ids[$id])) {
                throw new UnexpectedValueException('Malformed or duplicate accepted upward deposit.');
            }
            $ids[$id] = $id;
        }

        return array_values($ids);
    }
}
