<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Events\PaymentEventReader;
use App\Kernel\Events\TimelineObservation;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\WithdrawalReasons\Application\Contracts\UsedWithdrawalReasons;
use Closure;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use stdClass;

/** Compare the recorded request and versioned assignment chain with domains/10 and backend/04 Flows 7–16/24. */
final readonly class WithdrawalTimelineReader
{
    private const NEXT = [
        'CREATED' => ['HOLD_PENDING'],
        'HOLD_PENDING' => ['PLAYER_BALANCE_HELD', 'HOLD_FAILED'],
        'PLAYER_BALANCE_HELD' => ['AGENT_ASSIGNED', 'CANCEL_PENDING'],
        'AGENT_ASSIGNED' => ['PROCESSING', 'AGENT_ASSIGNED', 'CANCEL_PENDING'],
        'PROCESSING' => ['AGENT_ASSIGNED', 'CANCEL_PENDING', 'PAYOUT_CLAIMED', 'FROZEN_FOR_REVIEW'],
        'FROZEN_FOR_REVIEW' => ['PAYOUT_CLAIMED', 'AGENT_ASSIGNED', 'CANCEL_PENDING'],
        'PAYOUT_CLAIMED' => ['PROVIDER_CONFIRM_PENDING', 'RECOVERY_PENDING', 'CONFIRMED', 'EXCEPTION_REVIEW'],
        'PROVIDER_CONFIRM_PENDING' => ['RECOVERY_PENDING', 'CONFIRMED', 'EXCEPTION_REVIEW'],
        'RECOVERY_PENDING' => ['CONFIRMED', 'EXCEPTION_REVIEW'],
        'EXCEPTION_REVIEW' => ['CONFIRMED', 'EXCEPTION_RESOLVED_CREDIT_AGENT', 'EXCEPTION_RESOLVED_UNPAID'],
        'CANCEL_PENDING' => ['PROVIDER_RELEASE_PENDING', 'CANCELLED'],
        'PROVIDER_RELEASE_PENDING' => ['CANCELLED'],
    ];

    public function __construct(
        private TenantReadSnapshot $snapshot,
        private PaymentEventReader $events,
        private UsedWithdrawalReasons $reasons,
    ) {}

    public function inspect(int $withdrawalId, int $maximumEvents): TimelineObservation
    {
        return $this->snapshot->run(fn (Connection $db,TenantId $tenant) => $this->inspectOnPrimary($db,$tenant,$withdrawalId,$maximumEvents));
    }

    /** @param Closure(stdClass,DateTimeImmutable):bool|null $witness */
    public function inspectOnPrimary(Connection $db,TenantId $tenant,int $withdrawalId,int $maximumEvents,?Closure $witness = null): TimelineObservation
    {
        $this->snapshot->assertActive($db, $tenant);
        if ($withdrawalId < 1 || $maximumEvents < 1 || $maximumEvents === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected positive withdrawal identity and event bound.');
        }
        $requests = $db->select(<<<'SQL'
            SELECT status, provider_hold_ref, payout_external_ref_id, provider_finality_ref,
                   assignment_version, redirect_count, max_reassignments, frozen_at, resolved_by_staff, agent_confirmed_unpaid FROM public.withdrawal_requests
            WHERE tenant_id = ? AND id = ? LIMIT 2
            SQL, [$tenant->value, $withdrawalId], false);
        if ($requests === []) {
            return TimelineObservation::MissingRequest;
        }
        if (count($requests) !== 1 || !is_string($requests[0]->status)) {
            return TimelineObservation::Inconsistent;
        }
        $request = $requests[0];
        $assignments = $db->select(<<<'SQL'
            SELECT assignment_version, agent_id, assigned_at, revoked_at, revoke_cause FROM public.withdrawal_assignments
            WHERE tenant_id = ? AND withdrawal_id = ? ORDER BY assignment_version LIMIT ?
            SQL, [$tenant->value, $withdrawalId, $maximumEvents + 1], false);
        if (count($assignments) > $maximumEvents) {
            return TimelineObservation::Incomplete;
        }
        if (!$this->assignmentChainMatches($request, array_values($assignments))) {
            return TimelineObservation::Inconsistent;
        }
        $allowsFinalityRef = in_array($request->status, ['CONFIRMED', 'CANCELLED', 'EXCEPTION_RESOLVED_CREDIT_AGENT', 'EXCEPTION_RESOLVED_UNPAID'], true);
        if (!$allowsFinalityRef && $request->provider_finality_ref !== null) {
            return TimelineObservation::Inconsistent;
        }
        $lastAssignment = $assignments === [] ? null : $assignments[array_key_last($assignments)];
        if (($request->status === 'FROZEN_FOR_REVIEW' && StoredInstant::tryParse($request->frozen_at) === null)
            || ($request->status !== 'FROZEN_FOR_REVIEW' && $request->frozen_at !== null)) {
            return TimelineObservation::Inconsistent;
        }
        $claimed = false;
        $latestDispositionRequiredUnpaid = false;
        $unresolvedDisposition = false;
        $version = 0;
        $result = $this->events->read($db, $tenant, 'WITHDRAWAL', $withdrawalId, $maximumEvents)
            ->compare($request->status, self::NEXT, function (stdClass $event, DateTimeImmutable $at) use ($witness, $db, $tenant, $withdrawalId, $request, $assignments, $lastAssignment, &$version, &$claimed, &$latestDispositionRequiredUnpaid, &$unresolvedDisposition): bool {
                if ($witness !== null && !$witness($event, $at)) {
                    return false;
                }
                $prior = $version;
                if ($event->to_status === 'FROZEN_FOR_REVIEW'
                    && !in_array($event->cause, ['AGENT_BLOCKED', 'AGENT_RISK_FROZEN', 'STAFF', 'EMERGENCY', 'HOLD_HORIZON', 'PROVIDER_HOLD_REVOKED'], true)) {
                    return false;
                }
                if ($event->from_status === 'FROZEN_FOR_REVIEW' && ($event->cause !== 'STAFF'
                    || !in_array($request->resolved_by_staff, [true, 1, '1', 't'], true)
                    || filter_var($event->actor_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false)) {
                    return false;
                }
                if ($event->to_status === 'PROCESSING' || ($event->to_status === 'PAYOUT_CLAIMED' && $event->from_status === 'PROCESSING')) {
                    $assignee = $assignments[$prior - 1] ?? null;
                    if ($event->cause !== 'AGENT_ACTION' || $assignee === null
                        || filter_var($event->actor_id, FILTER_VALIDATE_INT) !== (int) $assignee->agent_id) {
                        return false;
                    }
                }
                $disposition = in_array($event->from_status, ['AGENT_ASSIGNED', 'PROCESSING', 'FROZEN_FOR_REVIEW'], true)
                    && in_array($event->to_status, ['AGENT_ASSIGNED', 'CANCEL_PENDING'], true);
                if ($disposition) {
                    $latestDispositionRequiredUnpaid = $event->from_status === 'PROCESSING';
                    // A system exhaustion marker alone cannot establish who attested to an unpaid payout.
                    if ($latestDispositionRequiredUnpaid && !in_array($event->cause, ['AGENT_ACTION', 'STAFF', 'PLAYER'], true)) {
                        $unresolvedDisposition = true;
                    }
                }
                if ($disposition && in_array($event->cause, ['AGENT_ACTION', 'STAFF', 'PLAYER'], true)) {
                    $actor = $event->cause === 'AGENT_ACTION' ? 'AGENT' : $event->cause;
                    $action = $event->to_status === 'AGENT_ASSIGNED' ? 'REDIRECT' : 'CANCEL';
                    $assignee = $assignments[$prior - 1] ?? null;
                    $actorId = filter_var($event->actor_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
                    if ($assignee === null || $actorId === false || ($actor === 'AGENT' && $actorId !== (int) $assignee->agent_id)
                        || !$this->reasons->matches($db, $tenant, $withdrawalId, $prior, $action,
                        $actor, $event->from_status === 'PROCESSING', $actorId)) {
                        return false;
                    }
                }
                if ($event->to_status === 'AGENT_ASSIGNED') {
                    ++$version;
                }
                if ($event->assignment_version !== null
                    && filter_var($event->assignment_version, FILTER_VALIDATE_INT) !== $version) {
                    return false;
                }
                if ($event->to_status === 'PLAYER_BALANCE_HELD' && !self::reference($request->provider_hold_ref)) {
                    return false;
                }
                if ($event->to_status === 'PAYOUT_CLAIMED') {
                    $claimed = true;
                }
                if ($event->to_status === 'PAYOUT_CLAIMED'
                    && filter_var($request->payout_external_ref_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false) {
                    return false;
                }
                if ($event->cause === 'PLAYER' && $event->to_status !== 'CREATED') {
                    if ($event->to_status !== 'CANCEL_PENDING'
                        || !in_array($event->from_status, ['PLAYER_BALANCE_HELD', 'AGENT_ASSIGNED'], true)
                        || ($event->from_status === 'AGENT_ASSIGNED' && ($lastAssignment?->revoked_at === null
                            || $lastAssignment->revoke_cause !== 'PLAYER_CANCELLED'))) {
                        return false;
                    }
                }

                return !in_array($event->to_status, ['CONFIRMED', 'CANCELLED'], true)
                    || self::reference($request->provider_finality_ref);
            });

        if ($result !== TimelineObservation::Consistent) {
            return $result;
        }
        if ($version !== count($assignments) || (!$claimed && $request->payout_external_ref_id !== null)
            || ($latestDispositionRequiredUnpaid && !in_array($request->agent_confirmed_unpaid, [true, 1, '1', 't'], true))) {
            return TimelineObservation::Inconsistent;
        }
        return $unresolvedDisposition ? TimelineObservation::Incomplete : TimelineObservation::Consistent;
    }

    /** @param list<stdClass> $assignments */
    private function assignmentChainMatches(stdClass $request, array $assignments): bool
    {
        $count = count($assignments);
        $redirects = max(0, $count - 1);
        $maximum = filter_var($request->max_reassignments, FILTER_VALIDATE_INT, ['options' => ['min_range' => 0]]);
        if (filter_var($request->assignment_version, FILTER_VALIDATE_INT) !== $count
            || filter_var($request->redirect_count, FILTER_VALIDATE_INT) !== $redirects || $maximum === false || $redirects > $maximum) {
            return false;
        }
        $agents = [];
        $previousRevocation = null;
        foreach ($assignments as $index => $assignment) {
            $agent = filter_var($assignment->agent_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
            $assigned = StoredInstant::tryParse($assignment->assigned_at);
            $revoked = StoredInstant::tryParse($assignment->revoked_at);
            if (filter_var($assignment->assignment_version, FILTER_VALIDATE_INT) !== $index + 1
                || $agent === false || isset($agents[$agent]) || $assigned === null
                || ($assignment->revoked_at !== null && ($revoked === null || $revoked < $assigned))
                || ($index + 1 < $count && $revoked === null)
                || ($previousRevocation !== null && $previousRevocation > $assigned)) {
                return false;
            }
            $agents[$agent] = true;
            $previousRevocation = $revoked;
        }
        if ($request->status === 'CANCELLED') {
            return $count === 0 || $previousRevocation !== null;
        }
        $requiresCurrentAssignee = in_array($request->status, ['AGENT_ASSIGNED', 'PROCESSING', 'FROZEN_FOR_REVIEW',
            'PAYOUT_CLAIMED', 'PROVIDER_CONFIRM_PENDING', 'RECOVERY_PENDING', 'CONFIRMED', 'EXCEPTION_REVIEW',
            'EXCEPTION_RESOLVED_CREDIT_AGENT', 'EXCEPTION_RESOLVED_UNPAID'], true);
        return !$requiresCurrentAssignee || ($count > 0 && $previousRevocation === null);
    }

    private static function reference(mixed $value): bool
    {
        return is_string($value) && trim($value) !== '';
    }
}
