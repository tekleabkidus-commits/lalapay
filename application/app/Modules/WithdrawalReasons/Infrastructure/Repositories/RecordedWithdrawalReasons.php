<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\WithdrawalReasons\Application\Contracts\UsedWithdrawalReasons;
use App\Modules\WithdrawalReasons\Domain\Rules\ProtectedReasonContract;
use Illuminate\Database\Connection;

final readonly class RecordedWithdrawalReasons implements UsedWithdrawalReasons
{
    public function __construct(private TenantContext $context) {}

    public function matchesCancellation(Connection $db, TenantId $tenant, int $withdrawalId, int $version,
        string $actor, int $actorId, bool $fromProcessing, ?string $revokedCause): bool
    {
        if (!$this->matches($db, $tenant, $withdrawalId, $version, 'CANCEL', $actor, $fromProcessing, $actorId)) {
            return false;
        }
        if ($revokedCause === null) {
            return true;
        }
        if ($actor === 'PLAYER') {
            return $revokedCause === 'PLAYER_CANCELLED';
        }
        $row = $db->selectOne(<<<'SQL'
            SELECT id FROM public.withdrawal_reason_snapshots WHERE tenant_id=? AND withdrawal_id=? AND assignment_version=?
            SQL, [$tenant->value,$withdrawalId,$version], false);
        $this->context->assertBinding($tenant);
        return $row !== null && filter_var($row->id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]) !== false
            && $revokedCause === 'CANCELLED:'.$row->id;
    }

    public function matches(Connection $db, TenantId $tenant, int $withdrawalId, int $version, string $action,
        string $actor, bool $requireUnpaid, int $eventActorId): bool
    {
        $this->context->assertBinding($tenant);
        $rows = $db->select(<<<'SQL'
            SELECT code, version, category, action, performance_impact, actor_type, actor_id, agent_confirmed_unpaid
            FROM public.withdrawal_reason_snapshots
            WHERE tenant_id = ? AND withdrawal_id = ? AND assignment_version = ? LIMIT 2
            SQL, [$tenant->value, $withdrawalId, $version], false);
        $this->context->assertBinding($tenant);
        if (count($rows) !== 1) {
            return false;
        }
        $reason = $rows[0];
        if (!is_string($reason->code) || trim($reason->code) === '' || $reason->action !== $action || $reason->actor_type !== $actor
            || !ProtectedReasonContract::matches($reason->code,$action,$reason->category,$reason->performance_impact)
            || !ProtectedReasonContract::selectableBy($reason->code,$actor)
            || filter_var($reason->version, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false
            || ($requireUnpaid && !in_array($reason->agent_confirmed_unpaid, [true, 1, '1', 't'], true))) {
            return false;
        }
        if ($eventActorId < 1 || filter_var($reason->actor_id, FILTER_VALIDATE_INT) !== $eventActorId) {
            return false;
        }
        if ($actor === 'PLAYER') {
            return $reason->code === 'PLAYER_CANCELLED_SYSTEM' && $reason->category === 'PLAYER_DETAILS'
                && $reason->performance_impact === 'NONE' && $action === 'CANCEL';
        }
        return in_array($actor, ['AGENT', 'STAFF'], true);
    }
}
