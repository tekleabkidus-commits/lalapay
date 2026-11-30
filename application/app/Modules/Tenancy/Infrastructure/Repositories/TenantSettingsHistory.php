<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Tenancy\Domain\Models\BoundTransactionSettings;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use UnexpectedValueException;

final readonly class TenantSettingsHistory
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function at(DateTimeImmutable $bindingTime): ?BoundTransactionSettings
    {
        $tenant = $this->context->current();
        $utc = new DateTimeZone('UTC');
        $at = $bindingTime->setTimezone($utc);
        // Derive the end in the same statement as the selected immutable version.
        $row = $this->connection->selectOne(<<<'SQL'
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
            new DateTimeImmutable($row->effective_from, $utc),
            $row->effective_to === null ? null : new DateTimeImmutable($row->effective_to, $utc),
            $at, self::integer($row->deposit_expiry_seconds), self::integer($row->agent_action_sla_seconds),
            self::integer($row->max_reassignments),
        );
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
