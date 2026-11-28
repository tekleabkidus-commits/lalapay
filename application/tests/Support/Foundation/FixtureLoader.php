<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Database\ConnectionInterface;

/** Explicit fresh A/B creation under a separately qualified loader, never app_migrate traffic. */
final readonly class FixtureLoader
{
    public function __construct(private ConnectionInterface $db, private TenantContext $context) {}

    /** @return array{A:int,B:int} */
    public function load(string $expectedDisposableDatabase, string $qualifiedLoaderRole, RecordFoundationProof $references): array
    {
        // Bind both members of a run-specific pair. Older independently named fixtures
        // still require the qualified identity, same-session query and rights checks.
        $usesRunIdentity = preg_match('/\Alp_[0-9a-f]{32}(?:_|\z)/D', $expectedDisposableDatabase)
            || preg_match('/\Alp_[0-9a-f]{32}(?:_|\z)/D', $qualifiedLoaderRole);
        if ($expectedDisposableDatabase === '' || in_array($expectedDisposableDatabase, ['postgres','template0','template1'], true)
            || !preg_match('/\A[a-z][a-z0-9_]{0,62}\z/D', $qualifiedLoaderRole)
            || in_array($qualifiedLoaderRole, ['app_migrate','app_rw','app_ro','postgres'], true)
            || ($usesRunIdentity && (!preg_match('/\Alp_[0-9a-f]{32}\z/D', $expectedDisposableDatabase)
                || $qualifiedLoaderRole !== $expectedDisposableDatabase.'_loader'))) {
            throw new \InvalidArgumentException('Explicit disposable database and dedicated qualified loader identity required.');
        }
        if ($this->context->currentOrNull() !== null || $this->db->transactionLevel() !== 0) {
            throw new \LogicException('Fixture load must start in a clean top-level execution.');
        }
        return $this->db->transaction(function () use ($expectedDisposableDatabase, $qualifiedLoaderRole, $references): array {
            // Verify the session that actually owns this transaction, including after a reconnect at BEGIN.
            $identity = $this->db->selectOne(<<<'SQL'
                SELECT current_database() AS database, current_user AS role, session_user AS session_role
                FROM pg_catalog.pg_roles AS login
                WHERE login.rolname = session_user AND login.rolcanlogin
                  AND NOT EXISTS (
                      SELECT 1 FROM pg_catalog.pg_roles AS granted
                      WHERE pg_catalog.pg_has_role(login.oid, granted.oid, 'MEMBER')
                        AND (granted.rolsuper OR granted.rolcreaterole OR granted.rolcreatedb
                             OR granted.rolreplication OR granted.rolbypassrls
                             OR granted.rolname IN ('app_rw', 'app_ro', 'app_migrate', 'postgres')
                             OR (granted.rolname ~ '^lp_[0-9a-f]{32}_' AND granted.oid <> login.oid)
                             OR granted.rolname ~ '^pg_')
                  )
                SQL, [], false);
            if (!is_object($identity) || ($identity->database ?? null) !== $expectedDisposableDatabase
                || ($identity->role ?? null) !== $qualifiedLoaderRole || ($identity->session_role ?? null) !== $qualifiedLoaderRole) {
                throw new \LogicException('Fixture connection identity differs from the qualified execution plan.');
            }
            // Catalog setup belongs to qualified global provisioning, with its own
            // truthful SaaS-scope audit. This loader cannot silently create/alter it.
            $currency = $this->db->selectOne("SELECT code, minor_units FROM public.currencies WHERE code = 'ETB' AND minor_units = 2 AND enabled = TRUE", [], false);
            if (!is_object($currency)) { throw new \LogicException('Source-defined enabled ETB/2 catalog prerequisite is absent.'); }
            $ids = [];
            foreach (['A' => $references->probeRef, 'B' => $references->eventId] as $label => $ref) {
                $row = $this->db->selectOne("INSERT INTO public.tenants (public_ref, name, operating_currency, timezone) VALUES (?, ?, 'ETB', 'Africa/Addis_Ababa') RETURNING id",
                    [$ref, 'E0 synthetic tenant '.$label], false);
                if (!is_object($row) || !isset($row->id) || filter_var($row->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false) {
                    throw new \LogicException('Fixture tenant insertion did not return an identity.');
                }
                $id = (int) $row->id;
                $this->context->run($id, function () use ($id, $ref, $references): void {
                    if (!$this->db->insert("INSERT INTO public.audit_events (tenant_id, actor_type, actor_id, action, entity_type, entity_id, after_value, reason, correlation_id) VALUES (?, 'SYSTEM', NULL, 'e0.fixture.tenant.created', 'TENANT', ?, ?::jsonb, 'Fresh synthetic fixture creation', ?)",
                        [$this->context->current()->value, $id, json_encode(['public_ref' => $ref, 'operating_currency' => 'ETB', 'timezone' => 'Africa/Addis_Ababa'], JSON_THROW_ON_ERROR), $references->correlationId->value])) {
                        throw new \RuntimeException('Fixture creation audit failed.');
                    }
                });
                $ids[$label] = $id;
            }
            return $ids;
        }, 1);
    }
}
