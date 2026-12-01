<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Events\PaymentEventReader;
use App\Kernel\Events\TimelineObservation;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use stdClass;

/** domains/07 §§4–5. Status and expiry evidence for one routed deposit, independent of posting. */
final readonly class RoutedDepositTimelineReader
{
    private const NEXT = [
        'CREATED' => ['NO_AGENT_AVAILABLE', 'AGENT_ASSIGNED'],
        'AGENT_ASSIGNED' => ['AWAITING_PAYMENT'],
        'AWAITING_PAYMENT' => ['EXPIRED', 'PAYMENT_SUBMITTED'],
        'PAYMENT_SUBMITTED' => ['PAYMENT_NOT_FOUND', 'PROVIDER_CREDIT_PENDING'],
        'PROVIDER_CREDIT_PENDING' => ['RECOVERY_PENDING', 'FAILED_PROVIDER', 'CONFIRMED'],
        'RECOVERY_PENDING' => ['FAILED_PROVIDER', 'CONFIRMED'],
    ];

    public function __construct(private TenantReadSnapshot $snapshot, private PaymentEventReader $events) {}

    public function inspect(int $depositId, int $maximumEvents): TimelineObservation
    {
        if ($depositId < 1 || $maximumEvents < 1 || $maximumEvents === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected positive deposit identity and event bound.');
        }
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($depositId, $maximumEvents) {
            $rows = $db->select(<<<'SQL'
                SELECT status, expiry_at FROM public.deposit_requests WHERE tenant_id = ? AND id = ? LIMIT 2
                SQL, [$tenant->value, $depositId], false);
            if ($rows === []) {
                return TimelineObservation::MissingRequest;
            }
            if (count($rows) !== 1 || !is_string($rows[0]->status)) {
                return TimelineObservation::Inconsistent;
            }
            $expiry = StoredInstant::tryParse($rows[0]->expiry_at);
            $assigned = !in_array($rows[0]->status, ['CREATED', 'NO_AGENT_AVAILABLE'], true);
            if (($assigned && $expiry === null) || (!$assigned && $rows[0]->expiry_at !== null)) {
                return TimelineObservation::Inconsistent;
            }

            return $this->events->read($db, $tenant, 'DEPOSIT', $depositId, $maximumEvents)
                ->compare($rows[0]->status, self::NEXT, static function (stdClass $event, DateTimeImmutable $at) use ($expiry): bool {
                    if ($event->cause === 'PLAYER' && !in_array($event->to_status, ['CREATED', 'PAYMENT_SUBMITTED'], true)) {
                        return false;
                    }
                    return $event->to_status !== 'EXPIRED' || ($expiry !== null && $at >= $expiry);
                });
        });
    }
}
