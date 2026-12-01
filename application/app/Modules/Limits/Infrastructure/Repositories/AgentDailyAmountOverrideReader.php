<?php

declare(strict_types=1);

namespace App\Modules\Limits\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Limits\Domain\ValueObjects\AgentDailyAmountLimitKey;
use App\Modules\Limits\Domain\ValueObjects\AgentDailyAmountOverrides;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Reads active daily-amount candidates from database/06 §5 on the primary. */
final readonly class AgentDailyAmountOverrideReader
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    /** The caller supplies the verified tenant agent/method. Exceptions represent unavailable or malformed evidence. */
    public function read(int $agentId, ?int $methodId, AgentDailyAmountLimitKey $key): AgentDailyAmountOverrides
    {
        if ($agentId < 1 || ($methodId !== null && $methodId < 1)) {
            throw new InvalidArgumentException('Invalid agent or payment method.');
        }
        $tenant = $this->context->current();
        $rows = $this->connection->select(<<<'SQL'
            SELECT payment_method_id, CAST(value AS TEXT) AS decimal_value, value_int
            FROM public.agent_limit_overrides
            WHERE tenant_id = ? AND agent_id = ? AND limit_key = ? AND active = TRUE
              AND (payment_method_id IS NULL OR payment_method_id = ?)
            LIMIT 3
            SQL, [$tenant->value, $agentId, $key->value, $methodId], false);
        $this->context->assertBinding($tenant);
        $method = $general = null;
        foreach ($rows as $row) {
            if (!is_string($row->decimal_value) || $row->value_int !== null) {
                throw new UnexpectedValueException('Malformed agent amount override.');
            }
            $value = Money::of($row->decimal_value, Currency::ETB);
            if ($value->toMinor() < 0) {
                throw new UnexpectedValueException('Negative agent amount override.');
            }
            if ($row->payment_method_id === null && $general === null) {
                $general = $value;
            } elseif ($methodId !== null && (is_int($row->payment_method_id) || is_string($row->payment_method_id))
                && (string) $row->payment_method_id === (string) $methodId && $method === null) {
                $method = $value;
            } else {
                throw new UnexpectedValueException('Agent amount override scope is duplicate or invalid.');
            }
        }

        return new AgentDailyAmountOverrides($tenant, $agentId, $methodId, $key, $method, $general);
    }
}
