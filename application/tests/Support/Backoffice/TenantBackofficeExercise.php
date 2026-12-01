<?php

declare(strict_types=1);

namespace Tests\Support\Backoffice;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Agents\Infrastructure\Repositories\TenantAgentStatusReader;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Infrastructure\Repositories\CurrentTenantStaffPermissions;
use App\Modules\Identity\Domain\ValueObjects\SessionBinding;
use App\Modules\Identity\Domain\ValueObjects\SessionObservation;
use App\Modules\Identity\Domain\ValueObjects\SessionRevocationState;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use App\Modules\Identity\Infrastructure\Repositories\TenantSessionRevocationReader;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use Illuminate\Database\SQLiteConnection;
use PDO;
use RuntimeException;

/** Local qualification of the Backoffice agent profile read. No HTTP handler or credential issuer. */
final readonly class TenantBackofficeExercise
{
    public function __construct(
        private SQLiteConnection $db, private PDO $audit, private TenantContext $context,
        private CurrentTenantStaffPermissions $permissions,
    ) {}

    /** @return array{public_ref:string,status:string}|null */
    public function read(string $fixtureProof, int $expectedTenant, int $agentId, DateTimeImmutable $now): ?array
    {
        if ($this->context->currentOrNull() !== null || $this->db->transactionLevel() !== 0 || $this->db->getPdo()->inTransaction()) {
            throw new RuntimeException('Qualification requires a clean unit of work.');
        }
        if ($this->audit->inTransaction() || $this->audit === $this->db->getPdo()
            || $this->audit->getAttribute(PDO::ATTR_ERRMODE) !== PDO::ERRMODE_EXCEPTION) {
            throw new RuntimeException('Qualification requires an independent committed audit receiver.');
        }
        $digest = hash('sha256', $fixtureProof);
        $principal = $this->principal($digest);
        $view = null;
        try {
            if ($principal !== null && $principal->tenant_id === $expectedTenant && $principal->realm === 'TENANT') {
                $view = $this->context->run($principal->tenant_id, function (TenantId $tenant) use ($principal, $digest, $agentId, $now): ?array {
                    return $this->permissions->readPermitted($tenant, 'TENANT', $principal->user_id, TenantStaffPermission::AgentView,
                        function (Connection $primary, TenantId $bound) use ($principal, $digest, $agentId, $now): ?array {
                            $stored = $this->principal($digest);
                            if ($stored === null || $stored->tenant_id !== $bound->value || $stored->user_id !== $principal->user_id
                                || $stored->realm !== 'TENANT' || !hash_equals($principal->session_ref, $stored->session_ref)
                                || $stored->revoked_at !== null) {
                                return null;
                            }
                            $session = new SessionBinding(UserRealm::Tenant, $bound, $stored->user_id, $stored->session_ref);
                            $times = array_map(StoredInstant::tryParse(...), [$stored->created_at, $stored->last_seen_at,
                                $stored->absolute_expires_at, $stored->idle_expires_at]);
                            if (in_array(null, $times, true)) {
                                return null;
                            }
                            $sessionRecord = new SessionObservation($session, $times[0], $times[1], $times[2], $times[3], null);
                            $sessions = new TenantSessionRevocationReader($primary, $this->context);
                            if (!$sessionRecord->matchesAt($session, $now)
                                || $sessions->inspectOnPrimary($primary, $bound, $session) !== SessionRevocationState::NoRecordedRevocation) {
                                return null;
                            }
                            $profile = (new TenantAgentStatusReader($primary, $this->context))->profileOnPrimary($primary, $bound, $agentId);
                            return $profile === null ? null : ['public_ref'=>$profile->publicReference, 'status'=>$profile->status->value];
                        }
                    );
                });
            }
            return $view;
        } finally {
            // Producer and evidence observer use separate local handles. Failure to record prevents delivery.
            $this->record($principal, $view !== null);
        }
    }

    private function record(?\stdClass $actor, bool $allowed): void
    {
        if ($this->audit->inTransaction() || !$this->audit->beginTransaction()) {
            throw new RuntimeException('Audit receiver cannot open a fresh transaction.');
        }
        try {
            $write = $this->audit->prepare("INSERT INTO qualification_trace(tenant_id,actor_id,realm,action,outcome) VALUES (?,?,?,'agents.view',?)");
            if (!$write->execute([$actor?->tenant_id, $actor?->user_id, $actor?->realm, $allowed ? 'ALLOWED' : 'DENIED'])
                || $write->rowCount() !== 1 || !$this->audit->commit()) {
                throw new RuntimeException('Required audit receipt did not commit.');
            }
        } catch (\Throwable $failure) {
            $this->rollbackAudit();
            throw $failure;
        }
    }

    private function rollbackAudit(): void
    {
        if ($this->audit->inTransaction()) {
            $this->audit->rollBack();
        }
    }

    private function principal(string $digest): ?\stdClass
    {
        $lookup = $this->db->getPdo()->prepare('SELECT tenant_id,user_id,realm,session_ref,created_at,last_seen_at,
            absolute_expires_at,idle_expires_at,revoked_at FROM fixture_server_sessions WHERE proof_digest=? LIMIT 2');
        $lookup->execute([$digest]);
        try {
            $record = $lookup->fetch(PDO::FETCH_OBJ);
            if ($record === false || $lookup->fetch(PDO::FETCH_OBJ) !== false || !is_int($record->tenant_id) || $record->tenant_id < 1
                || !is_int($record->user_id) || $record->user_id < 1 || !is_string($record->session_ref) || trim($record->session_ref) === ''
                || !in_array($record->realm, ['TENANT','SAAS','AGENT'], true)) {
                return null;
            }
            return $record;
        } finally {
            $lookup->closeCursor();
        }
    }
}
