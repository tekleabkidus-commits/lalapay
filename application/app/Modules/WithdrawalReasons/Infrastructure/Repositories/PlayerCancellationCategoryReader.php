<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use Illuminate\Database\Connection;

/** frontend/05 §4 and domains/11 §7. Read the reason as used, including protected actor-specific copy. */
final readonly class PlayerCancellationCategoryReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function forAssignment(Connection $db, TenantId $tenant, int $withdrawal, int $version): ?string
    {
        $this->snapshot->assertActive($db,$tenant);
        $rows = $db->select('SELECT code, category, actor_type, action, version, performance_impact FROM public.withdrawal_reason_snapshots
            WHERE tenant_id=? AND withdrawal_id=? AND assignment_version=? LIMIT 2',[$tenant->value,$withdrawal,$version],false);
        $row = count($rows) === 1 ? $rows[0] : null;
        if (!$row || $row->action !== 'CANCEL' || !is_string($row->code) || trim($row->code) === ''
            || !is_string($row->category) || trim($row->category) === ''
            || filter_var($row->version,FILTER_VALIDATE_INT,['options'=>['min_range'=>1]]) === false) {
            return null;
        }
        return match ($row->code) {
            'PLAYER_CANCELLED_SYSTEM' => $row->actor_type === 'PLAYER' && $row->category === 'PLAYER_DETAILS' && $row->performance_impact === 'NONE' ? 'playerCancelled' : null,
            'PROVIDER_HOLD_REVOKED_SYSTEM' => $row->actor_type === 'SYSTEM' && $row->category === 'SYSTEM' && $row->performance_impact === 'NONE' ? 'providerCancelled' : null,
            'INVALID_ACCOUNT_NUMBER','ACCOUNT_NOT_FOUND','ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT' =>
                $row->category === 'PLAYER_DETAILS' && $row->performance_impact === 'NONE' ? 'destinationIssue' : null,
            default => match ($row->category) {
                'PLAYER_DETAILS' => 'destinationIssue',
                'AGENT','EXTERNAL','SYSTEM' => 'operational',
                default => 'generic',
            },
        };
    }
}
