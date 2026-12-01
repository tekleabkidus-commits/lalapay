<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use Illuminate\Database\Connection;

/** The five §7 seeds plus the R-005 and CHG-0005 additions in domains/11. */
final readonly class ProtectedReasonSeedReader
{
    private const REQUIRED = [
        'ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT' => ['CANCEL', 'PLAYER_DETAILS'],
        'INVALID_ACCOUNT_NUMBER' => ['CANCEL', 'PLAYER_DETAILS'],
        'ACCOUNT_NOT_FOUND' => ['CANCEL', 'PLAYER_DETAILS'],
        'ROUTING_EXHAUSTED' => ['CANCEL', 'SYSTEM'],
        'AGENT_UNAVAILABLE_SYSTEM' => ['REDIRECT', 'SYSTEM'],
        // R-005 fixes actor, action and impact but leaves the category unspecified.
        'HOLD_HORIZON_SYSTEM' => ['CANCEL', null],
        'PLAYER_CANCELLED_SYSTEM' => ['CANCEL', 'PLAYER_DETAILS'],
        'PROVIDER_HOLD_REVOKED_SYSTEM' => ['CANCEL', 'SYSTEM'],
    ];

    public function __construct(private TenantContext $context) {}

    /** Report the persisted seed group. Reordering or translating a label does not change its identity. */
    public function inspect(Connection $connection, TenantId $tenant): SeedObservation
    {
        $this->context->assertBinding($tenant);
        $rows = $connection->table('public.tenant_withdrawal_reasons')
            ->where('tenant_id', $tenant->value)->whereIn('code', array_keys(self::REQUIRED))
            ->useWritePdo()->get(['code', 'action', 'category', 'performance_impact', 'protected_by_saas', 'active', 'version']);
        $this->context->assertBinding($tenant);
        if ($rows->isEmpty()) {
            return SeedObservation::Absent;
        }
        $seen = [];
        foreach ($rows as $row) {
            [$action, $category] = self::REQUIRED[$row->code];
            if (isset($seen[$row->code]) || $row->action !== $action
                || !is_string($row->category) || trim($row->category) === ''
                || ($category !== null && $row->category !== $category)
                || $row->performance_impact !== 'NONE' || !in_array($row->protected_by_saas, [true, 1, '1'], true)
                || !in_array($row->active, [true, 1, '1'], true)
                || filter_var($row->version, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false) {
                return SeedObservation::Failed;
            }
            $seen[$row->code] = true;
        }

        return count($seen) === count(self::REQUIRED) ? SeedObservation::Verified : SeedObservation::Failed;
    }
}
