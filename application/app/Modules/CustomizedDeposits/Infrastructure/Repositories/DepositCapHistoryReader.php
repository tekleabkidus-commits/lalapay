<?php

declare(strict_types=1);

namespace App\Modules\CustomizedDeposits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Deposits\Application\Contracts\DepositDailyUsage;
use App\Modules\Deposits\Application\Contracts\DepositDailyUsageSource;
use App\Modules\FloatLedger\Application\Contracts\ReservationSourceReader;
use App\Modules\Tenancy\Application\Contracts\HistoricalCapWindowVerifier;
use Illuminate\Database\Connection;
use UnexpectedValueException;

/** Composes assignment-day base and confirmation-day delta under the same committed observation. */
final readonly class DepositCapHistoryReader
{
    public function __construct(
        private TenantReadSnapshot $snapshot,
        private DepositDailyUsageSource $baseSource,
        private ReservationSourceReader $depositSource,
        private HistoricalCapWindowVerifier $windows,
    ) {}

    public function read(int $agentId, string $capDay, int $maximumRows): DepositDailyUsage
    {
        return $this->snapshot->run(function (Connection $primary, TenantId $tenant) use ($agentId, $capDay, $maximumRows) {
            $base = $this->baseSource->readOnPrimary($primary, $tenant, $agentId, $capDay, $maximumRows);
            if ($base->tenant !== $tenant || $base->agentId !== $agentId || $base->capDay !== $capDay) {
                throw new UnexpectedValueException('Deposit cap base does not match its scope.');
            }

            $unverified = array_fill_keys($this->baseSource->acceptedUpwardIds($primary, $tenant, $agentId, $maximumRows), true);
            $rows = $primary->select(<<<'SQL'
                SELECT deposit_id, customization_type, delta_cap_day, delta_cap_event_at, delta_cap_settings_history_id,
                       delta_cap_window_from, delta_cap_window_to, CAST(requested_amount AS TEXT) AS requested_amount,
                       CAST(confirmed_amount AS TEXT) AS confirmed_amount
                FROM public.deposit_customization_metadata
                WHERE tenant_id = ? AND agent_id = ? AND (customization_type = 'UPWARD' OR delta_cap_day IS NOT NULL)
                LIMIT ?
                SQL, [$tenant->value, $agentId, $maximumRows + 1], false);
            if (count($rows) > $maximumRows) {
                throw new UnexpectedValueException('Deposit customization history exceeds the observation budget.');
            }

            $total = $base->retainedAmount;
            foreach ($rows as $row) {
                $id = filter_var($row->deposit_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
                if ($id === false || !isset($unverified[$id]) || $row->customization_type !== 'UPWARD'
                    || !is_string($row->requested_amount) || !is_string($row->confirmed_amount)) {
                    throw new UnexpectedValueException('Malformed deposit cap delta.');
                }
                unset($unverified[$id]);
                $historyId = filter_var($row->delta_cap_settings_history_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
                if ($historyId === false || !is_string($row->delta_cap_day)
                    || !$this->windows->verifiesCapWindow(
                        $primary,
                        $tenant,
                        $row->delta_cap_day,
                        $historyId,
                        StoredInstant::parse($row->delta_cap_window_from),
                        StoredInstant::parse($row->delta_cap_window_to),
                        StoredInstant::parse($row->delta_cap_event_at),
                    )) {
                    throw new UnexpectedValueException('Deposit delta lacks its effective historical cap window.');
                }
                $requested = Money::of($row->requested_amount, Currency::ETB);
                $confirmed = Money::of($row->confirmed_amount, Currency::ETB);
                $source = $this->depositSource->read($primary, $tenant, $id);
                if (!$requested->isPositive() || $confirmed->compareTo($requested) <= 0
                    || $source === null || $source->tenant !== $tenant || $source->type !== 'DEPOSIT'
                    || $source->id !== $id || $source->agentId !== $agentId
                    || !$source->amount->equals($requested) || $source->confirmedAmount?->equals($confirmed) !== true
                    || !in_array($source->status, ['PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING', 'CONFIRMED', 'FAILED_PROVIDER'], true)) {
                    throw new UnexpectedValueException('Deposit cap delta does not match its accepted source.');
                }
                if ($source->status !== 'FAILED_PROVIDER' && $row->delta_cap_day === $capDay) {
                    $total = $total->add($confirmed->subtract($requested));
                }
            }

            if ($unverified !== []) {
                throw new UnexpectedValueException('Accepted upward deposits are missing owned cap metadata.');
            }

            return new DepositDailyUsage($tenant, $agentId, $capDay, $total, $base->assignmentCount);
        });
    }
}
