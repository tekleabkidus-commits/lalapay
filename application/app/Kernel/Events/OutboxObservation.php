<?php

declare(strict_types=1);

namespace App\Kernel\Events;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use InvalidArgumentException;

/** Safe transport metadata for one stored event. Publication does not prove consumer delivery. */
final readonly class OutboxObservation
{
    public function __construct(
        public TenantId $tenant, public string $eventId, public string $eventType, public int $schemaVersion,
        public string $resourceType, public int $resourceId, public ?int $resourceVersion,
        public OutboxPublication $status, public int $attemptCount, public DateTimeImmutable $availableAt,
        public ?DateTimeImmutable $publishedAt,
    ) {}

    /** Compare committed consumer receipts. The consumer still owns its transactional claim and CAS. */
    public function reviewDelivery(string $consumer, ?OutboxConsumerReceipt $byEventId, ?OutboxConsumerReceipt $latestForResource): OutboxDeliveryDisposition
    {
        if (trim($consumer) === '') {
            throw new InvalidArgumentException('A consumer identity is required.');
        }
        foreach ([$byEventId, $latestForResource] as $receipt) {
            if ($receipt !== null && ($receipt->consumer !== $consumer || $receipt->event->tenant->value !== $this->tenant->value
                || $receipt->event->resourceType !== $this->resourceType || $receipt->event->resourceId !== $this->resourceId)) {
                throw new InvalidArgumentException('Receipt is outside this consumer and resource scope.');
            }
            if ($receipt !== null && $receipt->event->eventId === $this->eventId
                && ($receipt->event->eventType !== $this->eventType || $receipt->event->schemaVersion !== $this->schemaVersion
                    || $receipt->event->resourceVersion !== $this->resourceVersion)) {
                throw new InvalidArgumentException('Event receipt conflicts with immutable outbox metadata.');
            }
        }
        if ($byEventId !== null && $byEventId->event->eventId !== $this->eventId) {
            throw new InvalidArgumentException('Event receipt does not identify this event.');
        }
        if ($byEventId !== null || $latestForResource?->event->eventId === $this->eventId) {
            return OutboxDeliveryDisposition::PreviouslyApplied;
        }
        $latestVersion = $latestForResource?->event->resourceVersion;
        if ($latestVersion !== null && $this->resourceVersion !== null && $this->resourceVersion < $latestVersion) {
            return OutboxDeliveryDisposition::OlderResourceVersion;
        }
        return OutboxDeliveryDisposition::RequiresConsumerGuards;
    }

    public function reviewDispatch(self $fresh, DateTimeImmutable $asOf, OutboxDispatchEvidence $evidence, int $maximumRetries): OutboxPublishAssessment
    {
        if ($maximumRetries < 0) {
            throw new InvalidArgumentException('Outbox retry policy must be nonnegative.');
        }
        if ($this->tenant->value !== $fresh->tenant->value || $this->eventId !== $fresh->eventId
            || $this->eventType !== $fresh->eventType || $this->schemaVersion !== $fresh->schemaVersion
            || $this->resourceType !== $fresh->resourceType || $this->resourceId !== $fresh->resourceId
            || $this->resourceVersion !== $fresh->resourceVersion) {
            throw new InvalidArgumentException('Dispatch observations identify different outbox events.');
        }
        if ($this->status !== $fresh->status || $this->attemptCount !== $fresh->attemptCount
            || $this->availableAt != $fresh->availableAt || $this->publishedAt != $fresh->publishedAt) {
            return OutboxPublishAssessment::StaleObservation;
        }
        if (!$fresh->dueForPublication($asOf)) {
            return OutboxPublishAssessment::NotDue;
        }
        return match ($evidence) {
            OutboxDispatchEvidence::AllDispatched => OutboxPublishAssessment::PublicationRecordExpected,
            OutboxDispatchEvidence::OutcomeUnknown => OutboxPublishAssessment::DeliveryUncertain,
            // The next failed attempt exceeds the configured maximum at this boundary.
            OutboxDispatchEvidence::DispatchFailed => $fresh->attemptCount >= $maximumRetries
                ? OutboxPublishAssessment::DeadLetterAndAlert : OutboxPublishAssessment::RetryAfterBackoff,
        };
    }

    public function dueForPublication(DateTimeImmutable $asOf): bool
    {
        return ($this->status === OutboxPublication::Pending || $this->status === OutboxPublication::Failed)
            && $this->availableAt <= $asOf;
    }
}
