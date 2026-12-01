<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\WithdrawalReasons\Domain\Rules\ProtectedReasonContract;
use Illuminate\Database\Connection;
use stdClass;

/** The five §7 seeds plus the R-005 and CHG-0005 additions in domains/11. */
final readonly class ProtectedReasonSeedReader
{
    public function __construct(private TenantContext $context) {}

    /** Report the persisted seed group. Reordering or translating a label does not change its identity. */
    public function inspect(Connection $connection, TenantId $tenant): SeedObservation
    {
        $this->context->assertBinding($tenant);
        $rows = $connection->table('public.tenant_withdrawal_reasons')
            ->where('tenant_id', $tenant->value)->whereIn('code', array_keys(ProtectedReasonContract::REQUIRED))
            ->useWritePdo()->get(['code', 'action', 'category', 'performance_impact', 'protected_by_saas', 'active', 'version']);
        $this->context->assertBinding($tenant);
        if ($rows->isEmpty()) {
            return SeedObservation::Absent;
        }
        $seen = [];
        foreach ($rows as $row) {
            if (!self::valid($row) || isset($seen[$row->code])) {
                return SeedObservation::Failed;
            }
            $seen[$row->code] = true;
        }

        return count($seen) === count(ProtectedReasonContract::REQUIRED) ? SeedObservation::Verified : SeedObservation::Failed;
    }

    /** @return array<string, int|null> Missing, duplicated or malformed rows cannot establish a seeded version. */
    public function cancellationVersions(Connection $db, TenantId $tenant): array
    {
        $this->context->assertBinding($tenant);
        $result = ['PLAYER_CANCELLED_SYSTEM'=>null, 'PROVIDER_HOLD_REVOKED_SYSTEM'=>null];
        foreach (array_keys($result) as $code) {
            $rows = $db->select('SELECT code, action, category, performance_impact, protected_by_saas, active, version
                FROM public.tenant_withdrawal_reasons WHERE tenant_id = ? AND code = ? LIMIT 2', [$tenant->value, $code], false);
            if (count($rows) === 1 && $rows[0]->code === $code && self::valid($rows[0])) {
                $result[$code] = (int) $rows[0]->version;
            }
        }
        $this->context->assertBinding($tenant);
        return $result;
    }

    private static function valid(stdClass $row): bool
    {
        return is_string($row->code) && array_key_exists($row->code, ProtectedReasonContract::REQUIRED)
            && is_string($row->action)
            && ProtectedReasonContract::matches($row->code, $row->action, $row->category, $row->performance_impact)
            && in_array($row->protected_by_saas, [true, 1, '1'], true) && in_array($row->active, [true, 1, '1'], true)
            && filter_var($row->version, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) !== false;
    }
}
