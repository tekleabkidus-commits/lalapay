<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\HistoricalCapWindowVerifier;
use App\Modules\Tenancy\Domain\Models\BoundTransactionSettings;
use App\Modules\Tenancy\Domain\Models\HistoricalDayWindow;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use UnexpectedValueException;

final readonly class TenantSettingsHistory implements HistoricalCapWindowVerifier
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function at(DateTimeImmutable $bindingTime): ?BoundTransactionSettings
    {
        return $this->atOnPrimary($this->connection, $this->context->current(), $bindingTime);
    }

    private function atOnPrimary(Connection $primary, TenantId $tenant, DateTimeImmutable $bindingTime): ?BoundTransactionSettings
    {
        $this->context->assertBinding($tenant);
        $utc = new DateTimeZone('UTC');
        $at = $bindingTime->setTimezone($utc);
        // Derive the end in the same statement as the selected immutable version.
        $row = $primary->selectOne(<<<'SQL'
            SELECT h.id, h.version, h.timezone, h.effective_from, h.deposit_expiry_seconds,
                   h.agent_action_sla_seconds, h.max_reassignments,
                   (SELECT MIN(n.effective_from) FROM public.tenant_settings_history n
                    WHERE n.tenant_id = h.tenant_id AND n.effective_from > h.effective_from) AS effective_to,
                   (SELECT COUNT(*) FROM public.tenant_settings_history other
                    WHERE other.tenant_id = h.tenant_id AND other.effective_from = h.effective_from) AS at_boundary
            FROM public.tenant_settings_history h
            WHERE h.tenant_id = ? AND h.effective_from <= ?
            ORDER BY h.effective_from DESC LIMIT 1
            SQL, [$tenant->value, $at->format('Y-m-d H:i:s.uP')], false);
        $this->context->assertBinding($tenant);
        if ($row === null) {
            return null;
        }
        if ((int) $row->at_boundary !== 1) {
            throw new UnexpectedValueException('Ambiguous tenant settings effective instant.');
        }

        return new BoundTransactionSettings(
            $tenant, self::integer($row->id), self::integer($row->version), new DateTimeZone($row->timezone),
            StoredInstant::parse($row->effective_from),
            $row->effective_to === null ? null : StoredInstant::parse($row->effective_to),
            $at, self::integer($row->deposit_expiry_seconds), self::integer($row->agent_action_sla_seconds),
            self::integer($row->max_reassignments),
        );
    }

    /** Verify that recorded day membership used the immutable settings version effective at consumption. */
    public function coversDayAt(HistoricalDayWindow $window, DateTimeImmutable $eventAt): bool
    {
        $this->context->assertBinding($window->tenant);
        if ($eventAt < $window->from || $eventAt >= $window->to) {
            return false;
        }
        $effective = $this->at($eventAt);

        return $effective !== null && $effective->historyId === $window->settingsHistoryId
            && $effective->timezone->getName() === $window->timezone->getName();
    }

    public function verifiesCapWindow(
        Connection $primary,
        TenantId $tenant,
        string $day,
        int $historyId,
        DateTimeImmutable $from,
        DateTimeImmutable $to,
        DateTimeImmutable $eventAt,
    ): bool {
        $effective = $this->atOnPrimary($primary, $tenant, $eventAt);
        if ($effective === null || $effective->historyId !== $historyId || $eventAt < $from || $eventAt >= $to) {
            return false;
        }

        new HistoricalDayWindow($tenant, $historyId, $day, $effective->timezone, $from, $to);

        return true;
    }

    /** PDO drivers can return native integer columns as decimal strings. */
    private static function integer(mixed $value): int
    {
        if (is_int($value) || (is_string($value) && (string) (int) $value === $value)) {
            return (int) $value;
        }

        throw new UnexpectedValueException('Invalid integer in tenant settings history.');
    }
}
