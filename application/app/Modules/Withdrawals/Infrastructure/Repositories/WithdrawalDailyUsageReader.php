<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Withdrawals\Application\Contracts\WithdrawalDailyUsage;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Withdrawal source contribution from domains/24 §§4.3,5 and database/02 §§5.7–5.8. */
final readonly class WithdrawalDailyUsageReader
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    /** Bounded observation. A deployed cap decision still needs complete history and the deciding account lock. */
    public function read(int $agentId, string $capDay, int $maximumRows): WithdrawalDailyUsage
    {
        $utc = new DateTimeZone('UTC');
        $label = DateTimeImmutable::createFromFormat('!Y-m-d', $capDay, $utc);
        if ($agentId < 1 || !$label || $label->format('Y-m-d') !== $capDay || $maximumRows < 1 || $maximumRows > 10_000) {
            throw new InvalidArgumentException('Invalid withdrawal cap observation scope.');
        }
        $tenant = $this->context->current();
        $rows = $this->connection->select(<<<'SQL'
            SELECT a.withdrawal_id, a.assignment_version, a.revoked_at, CAST(w.amount AS TEXT) AS decimal_amount, w.currency, w.status,
                   CASE WHEN EXISTS (
                       SELECT 1 FROM public.withdrawal_assignments next
                       WHERE next.tenant_id = a.tenant_id AND next.withdrawal_id = a.withdrawal_id
                         AND next.assignment_version > a.assignment_version
                   ) THEN 1 ELSE 0 END AS has_successor,
                   (SELECT COUNT(*) FROM public.withdrawal_assignments next
                    WHERE next.tenant_id = a.tenant_id AND next.withdrawal_id = a.withdrawal_id
                      AND next.assignment_version = a.assignment_version + 1
                      AND next.agent_id <> a.agent_id) AS immediate_other_successors,
                   CASE WHEN EXISTS (
                       SELECT 1 FROM public.withdrawal_assignments next
                       WHERE next.tenant_id = a.tenant_id AND next.withdrawal_id = a.withdrawal_id
                         AND next.assignment_version > a.assignment_version AND next.agent_id = a.agent_id
                   ) THEN 1 ELSE 0 END AS repeated_assignee
            FROM public.withdrawal_assignments a
            LEFT JOIN public.withdrawal_requests w ON w.tenant_id = a.tenant_id AND w.id = a.withdrawal_id
            WHERE a.tenant_id = ? AND a.agent_id = ? AND a.cap_day = ?
            LIMIT ?
            SQL, [$tenant->value, $agentId, $capDay, $maximumRows + 1], false);
        $this->context->assertBinding($tenant);
        if (count($rows) > $maximumRows) {
            throw new UnexpectedValueException('Withdrawal cap history exceeds the observation budget.');
        }
        $total = Money::ofMinor(0, Currency::ETB);
        $seen = [];
        foreach ($rows as $row) {
            if ((!is_int($row->withdrawal_id) && !is_string($row->withdrawal_id)) || isset($seen[$row->withdrawal_id])
                || $row->currency !== Currency::ETB->value || !is_string($row->decimal_amount)
                || !is_string($row->status) || !in_array($row->status, [
                    'AGENT_ASSIGNED', 'PROCESSING', 'FROZEN_FOR_REVIEW', 'PAYOUT_CLAIMED', 'PROVIDER_CONFIRM_PENDING',
                    'RECOVERY_PENDING', 'CANCEL_PENDING', 'PROVIDER_RELEASE_PENDING', 'CANCELLED', 'CONFIRMED',
                    'EXCEPTION_REVIEW', 'EXCEPTION_RESOLVED_CREDIT_AGENT', 'EXCEPTION_RESOLVED_UNPAID',
                ], true)) {
                throw new UnexpectedValueException('Malformed or missing withdrawal assignment source.');
            }
            $seen[$row->withdrawal_id] = true;
            $amount = Money::of($row->decimal_amount, Currency::ETB);
            $redirected = in_array($row->has_successor, [1, '1'], true);
            if (!$amount->isPositive() || filter_var($row->assignment_version, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false
                || in_array($row->repeated_assignee, [1, '1'], true) || ($redirected &&
                    ($row->revoked_at === null || !in_array($row->immediate_other_successors, [1, '1'], true)))) {
                throw new UnexpectedValueException('Invalid withdrawal amount or redirect history.');
            }
            if (!$redirected && !in_array($row->status, ['CANCELLED', 'EXCEPTION_RESOLVED_UNPAID'], true)) {
                $total = $total->add($amount);
            }
        }

        return new WithdrawalDailyUsage($tenant, $agentId, $capDay, $total, count($rows));
    }
}
