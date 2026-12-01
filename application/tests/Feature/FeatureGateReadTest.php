<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\FeatureToggles\Application\Contracts\FeatureDependencies;
use App\Modules\FeatureToggles\Application\Contracts\FeatureKey;
use App\Modules\FeatureToggles\Infrastructure\Repositories\DatabaseFeatureGate;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;

#[RequiresPhpExtension('pdo_sqlite')]
final class FeatureGateReadTest extends TestCase
{
    private SQLiteConnection $db;
    private TenantContext $context;

    protected function setUp(): void
    {
        $this->context = new TenantContext();
        $this->db = new SQLiteConnection(new PDO('sqlite::memory:'));
        $this->db->unprepared(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.platform_feature_boundaries(tenant_id INTEGER, key TEXT, PRIMARY KEY(tenant_id,key));
            CREATE TABLE public.tenant_features(tenant_id INTEGER, key TEXT, enabled BOOLEAN, PRIMARY KEY(tenant_id,key));
            CREATE TABLE public.agent_feature_allowances(tenant_id INTEGER, agent_id INTEGER, key TEXT, enabled BOOLEAN,
                PRIMARY KEY(tenant_id,agent_id,key));
            SQL);
    }

    public static function catalog(): iterable
    {
        yield ['manual_deposits', false, true];
        yield ['deposit_proof_upload', true, false];
        yield ['outbound_webhooks', true, false];
        yield ['telegram_notifications', true, true];
        yield ['psp_callback_deposits', false, false];
        yield ['withdrawal_payout_proof_required', false, false];
        yield ['player_withdrawal_cancel', true, false];
        yield ['agent_topup_requests', false, true];
        yield ['agent_cashout_requests', false, true];
        yield ['parent_subagent_transfers', false, true];
        yield ['tenant_reconciliation_feed', true, false];
    }

    #[DataProvider('catalog')]
    public function test_catalog_and_independent_layers(string $name, bool $default, bool $allowance): void
    {
        $key = FeatureKey::from($name);
        self::assertCount(11, FeatureKey::cases());
        self::assertSame($default, $key->defaultEnabled());
        self::assertSame($allowance, $key->requiresAgentAllowance());
        $tenant = $this->context->bind(7);
        $dependencyMet = true;
        $dependencies = $this->createStub(FeatureDependencies::class);
        $dependencies->method('metFor')->willReturnCallback(
            static function ($owner, $feature, $agentId) use ($tenant, $key, &$dependencyMet): bool {
                self::assertSame($tenant, $owner);
                self::assertSame($key, $feature);
                self::assertContains($agentId, [null, 23, 24]);
                return $dependencyMet;
            }
        );
        $gate = new DatabaseFeatureGate($this->db, $this->context, $dependencies);

        // The other company has a complete row set for the same key and agent id.
        $this->db->insert('INSERT INTO public.platform_feature_boundaries VALUES (8,?)', [$name]);
        $this->db->insert('INSERT INTO public.tenant_features VALUES (8,?,1)', [$name]);
        $this->db->insert('INSERT INTO public.agent_feature_allowances VALUES (8,23,?,1)', [$name]);
        self::assertFalse($gate->tenantEnabled($key));

        $this->db->insert('INSERT INTO public.platform_feature_boundaries VALUES (7,?)', [$name]);
        self::assertFalse($gate->tenantEnabled($key));
        $this->db->insert('INSERT INTO public.tenant_features VALUES (7,?,0)', [$name]);
        self::assertFalse($gate->tenantEnabled($key));
        $this->db->update('UPDATE public.tenant_features SET enabled=1 WHERE tenant_id=7 AND key=?', [$name]);
        self::assertTrue($gate->tenantEnabled($key));
        self::assertSame(!$allowance, $gate->agentEnabled($key, 23));

        $this->db->insert('INSERT INTO public.agent_feature_allowances VALUES (7,23,?,0)', [$name]);
        self::assertSame(!$allowance, $gate->agentEnabled($key, 23));
        $this->db->update('UPDATE public.agent_feature_allowances SET enabled=1 WHERE tenant_id=7 AND agent_id=23 AND key=?', [$name]);
        self::assertTrue($gate->agentEnabled($key, 23));
        self::assertSame(!$allowance, $gate->agentEnabled($key, 24));
        $dependencyMet = false;
        self::assertSame($key === FeatureKey::PlayerWithdrawalCancel, $gate->agentEnabled($key, 23));
        $dependencyMet = true;

        $this->db->delete('DELETE FROM public.platform_feature_boundaries WHERE tenant_id=7 AND key=?', [$name]);
        $this->db->statement('PRAGMA query_only=ON');
        self::assertFalse($gate->agentEnabled($key, 23));
        self::assertSame(1, $this->db->scalar('SELECT enabled FROM public.tenant_features WHERE tenant_id=7 AND key=?', [$name]));
    }

    public function test_missing_binding_stops_lookup(): void
    {
        $gate = new DatabaseFeatureGate($this->db, $this->context, $this->createStub(FeatureDependencies::class));
        $this->expectException(MissingTenantContextException::class);
        $gate->tenantEnabled(FeatureKey::PlayerWithdrawalCancel);
    }

    public function test_owner_callback_cannot_replace_tenant_binding(): void
    {
        $this->context->bind(7);
        $this->db->unprepared("INSERT INTO public.platform_feature_boundaries VALUES (7,'outbound_webhooks');
            INSERT INTO public.tenant_features VALUES (7,'outbound_webhooks',1); PRAGMA query_only=ON");
        $dependencies = $this->createStub(FeatureDependencies::class);
        $dependencies->method('metFor')->willReturnCallback(function (): bool {
            $this->context->clear();
            $this->context->bind(7);
            return true;
        });
        $gate = new DatabaseFeatureGate($this->db, $this->context, $dependencies);
        $this->expectException(\LogicException::class);
        $this->expectExceptionMessage('execution unit has ended');
        $gate->tenantEnabled(FeatureKey::OutboundWebhooks);
    }
}
