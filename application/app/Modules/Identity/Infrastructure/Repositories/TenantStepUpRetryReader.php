<?php

declare(strict_types=1);

namespace App\Modules\Identity\Infrastructure\Repositories;

use App\Kernel\Clock\Clock;
use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Identity\Domain\ValueObjects\SessionObservation;
use App\Modules\Identity\Domain\ValueObjects\StepUpObservation;
use App\Modules\Identity\Domain\ValueObjects\StepUpReplayIntent;
use App\Modules\Identity\Domain\ValueObjects\UserRealm;
use Illuminate\Database\Connection;
use PDO;

/** Compare a server-store session and two keyed intents to committed Identity evidence (database/07 §§3,6). */
final readonly class TenantStepUpRetryReader
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function matchesRecordedRetry(
        ?SessionObservation $session,
        StepUpReplayIntent $original,
        StepUpReplayIntent $retry,
        int $eventId,
        int $windowSeconds,
        Clock $clock,
    ): bool {
        $tenant = $this->context->current();
        if ($session === null || $session->binding->tenant !== $tenant || $session->binding->realm !== UserRealm::Tenant
            || $eventId < 1 || $windowSeconds < 1) {
            return false;
        }

        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            static function (Connection $primary) use ($session, $tenant, $eventId, $original, $retry, $windowSeconds, $clock): bool {
                // Direct PDO keeps hashed session references out of query-event bindings.
                $query = $primary->getPdo()->prepare(<<<'SQL'
                    SELECT u.status, u.mfa_enrolled, s.session_ref, s.revoked_at, s.user_realm,
                           e.session_ref AS event_session, e.user_realm AS event_realm, e.action_type, e.succeeded, e.created_at
                    FROM public.tenant_users u
                    JOIN public.user_sessions s ON s.user_id = u.id AND s.user_realm = 'TENANT'
                    JOIN public.mfa_reauth_events e ON e.user_id = u.id AND e.user_realm = 'TENANT'
                    WHERE u.tenant_id = ? AND u.id = ? AND s.session_ref = ? AND e.id = ?
                    LIMIT 2
                    SQL);
                $binding = $session->binding;
                $ref = $binding->storedReference();
                $query->execute([$tenant->value, $binding->userId, $ref, $eventId]);
                try {
                    $row = $query->fetch(PDO::FETCH_ASSOC);
                    if ($row === false || $query->fetch(PDO::FETCH_ASSOC) !== false || $row['user_realm'] !== 'TENANT'
                        || $row['event_realm'] !== 'TENANT' || $row['session_ref'] !== $ref || $row['event_session'] !== $ref
                        || $row['revoked_at'] !== null || $row['status'] !== 'ACTIVE'
                        || !in_array($row['mfa_enrolled'], [true, 1, '1'], true)
                        || !in_array($row['succeeded'], [true, 1, '1'], true)
                        || !is_string($row['action_type']) || trim($row['action_type']) === '') {
                        return false;
                    }
                    $time = StoredInstant::tryParse($row['created_at']);
                    if ($time === null) {
                        return false;
                    }
                    $event = new StepUpObservation($eventId, $binding, $row['action_type'], true, $time);
                    return $original->matchesFreshRetry($retry, $event, $session, $windowSeconds, $clock);
                } finally {
                    $query->closeCursor();
                }
            }
        );
    }
}
