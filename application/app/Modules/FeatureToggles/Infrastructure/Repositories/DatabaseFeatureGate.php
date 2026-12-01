<?php

declare(strict_types=1);

namespace App\Modules\FeatureToggles\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\FeatureToggles\Application\Contracts\FeatureDependencies;
use App\Modules\FeatureToggles\Application\Contracts\FeatureGate;
use App\Modules\FeatureToggles\Application\Contracts\FeatureKey;
use Illuminate\Database\Connection;
use InvalidArgumentException;

final readonly class DatabaseFeatureGate implements FeatureGate
{
    public function __construct(
        private Connection $connection,
        private TenantContext $context,
        private FeatureDependencies $dependencies,
    ) {}

    public function tenantEnabled(FeatureKey $key): bool
    {
        return $this->enabled($key, null);
    }

    public function agentEnabled(FeatureKey $key, int $agentId): bool
    {
        if ($agentId < 1) {
            throw new InvalidArgumentException('Agent identifier must be positive.');
        }

        return $this->enabled($key, $agentId);
    }

    /** @return array{enableable:bool, configured:?bool, effective:bool}|null */
    public function playerCancellationConfiguration(): ?array
    {
        return (new TenantReadSnapshot($this->connection, $this->context))->run(function (Connection $db, TenantId $tenant) {
            $key = FeatureKey::PlayerWithdrawalCancel;
            $boundary = $db->select('SELECT key FROM public.platform_feature_boundaries WHERE tenant_id=? AND key=? LIMIT 2',
                [$tenant->value, $key->value], false);
            $toggles = $db->select('SELECT enabled FROM public.tenant_features WHERE tenant_id=? AND key=? LIMIT 2',
                [$tenant->value, $key->value], false);
            if (count($boundary) > 1 || count($toggles) > 1) {
                return null;
            }
            $configured = null;
            if ($toggles !== []) {
                $flag = $toggles[0]->enabled;
                if (!in_array($flag, [true,false,1,0,'1','0'], true)) {
                    return null;
                }
                $configured = in_array($flag, [true,1,'1'], true);
            }
            // This feature has no agent allowance or additional dependency. Actual order cancellability is a separate read.
            return ['enableable' => $boundary !== [], 'configured' => $configured, 'effective' => $this->tenantEnabled($key)];
        });
    }

    private function enabled(FeatureKey $key, ?int $agentId): bool
    {
        $tenant = $this->context->current();
        // Missing boundary or unseeded tenant row cannot inherit an ON default at read time.
        $row = $this->connection->selectOne(<<<'SQL'
            SELECT CASE WHEN a.enabled THEN 1 ELSE 0 END AS agent_enabled
            FROM public.platform_feature_boundaries b
            JOIN public.tenant_features f ON f.tenant_id = b.tenant_id AND f.key = b.key
            LEFT JOIN public.agent_feature_allowances a
              ON a.tenant_id = b.tenant_id AND a.key = b.key AND a.agent_id = ?
            WHERE b.tenant_id = ? AND b.key = ? AND f.enabled = TRUE
            SQL, [$agentId, $tenant->value, $key->value], false);
        $this->context->assertBinding($tenant);

        if ($row === null || ($agentId !== null && $key->requiresAgentAllowance() && (int) $row->agent_enabled !== 1)) {
            return false;
        }

        $enabled = $key === FeatureKey::PlayerWithdrawalCancel || $this->dependencies->metFor($tenant, $key, $agentId);
        $this->context->assertBinding($tenant);

        return $enabled;
    }
}
