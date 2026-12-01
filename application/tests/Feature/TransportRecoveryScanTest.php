<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Events\OutboxConsumerReceipt;
use App\Kernel\Events\OutboxDeliveryDisposition;
use App\Kernel\Events\OutboxDispatchEvidence;
use App\Kernel\Events\OutboxPublishAssessment;
use App\Kernel\Financial\TenantOutboxReader;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantCallbackRecoveryScan;
use DateTimeImmutable;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\OfflineProviderDatabase;
use UnexpectedValueException;

final class TransportRecoveryScanTest extends TestCase
{
    private const NOW = '2026-09-03T12:00:00.000000Z';

    public function test_inbox_pages_only_unprocessed_signature_valid_rows_and_rechecks_immutable_identity(): void
    {
        $db = new OfflineProviderDatabase();
        $scan = new TenantCallbackRecoveryScan($db->snapshot);
        foreach ([[1,7,3,0,null,null], [2,7,3,1,self::NOW,'OK'], [3,8,4,1,null,null], [4,7,5,1,null,null],
            [5,7,3,1,null,null], [6,7,3,1,null,'MISMATCH'], [7,7,3,1,self::NOW,null], [8,7,3,1,null,null]] as [$id,$tenant,$integration,$valid,$processed,$result]) {
            $db->store('INSERT INTO public.inbound_provider_callbacks
                (id,tenant_id,integration_id,provider_event_ref,event_type,body_digest,signature_valid,received_at,processed_at,processing_result)
                VALUES (?,?,?,? ,?,?,?,?,?,?)', [$id,$tenant,$integration,'event-'.$id,'credit','digest-'.$id,$valid,self::NOW,$processed,$result]);
        }
        [$first] = $scan->pending($db->tenant, 3, 0, 1);
        [$second] = $scan->pending($db->tenant, 3, $first->inboxId, 1);
        self::assertSame([5,8], [$first->inboxId, $second->inboxId]);
        self::assertSame([], $scan->pending($db->tenant, 3, 8, 1));
        self::assertTrue($scan->stillPending($first));
        $db->store("UPDATE public.inbound_provider_callbacks SET body_digest='different' WHERE id=5");
        self::assertFalse($scan->stillPending($first));
        $db->store('UPDATE public.inbound_provider_callbacks SET signature_valid=0 WHERE id=8');
        self::assertFalse($scan->stillPending($second));
        $db->context->clear();
        $db->context->bind(7);
        $this->expectException(InvalidArgumentException::class);
        $scan->stillPending($first);
    }

    public static function publicationReads(): iterable
    {
        yield 'single event lookup' => [false];
        yield 'due scan' => [true];
    }

    #[DataProvider('publicationReads')]
    public function test_availability_cannot_precede_creation_and_equal_offset_instants_are_accepted(bool $usePage): void
    {
        $db = new OfflineProviderDatabase();
        $reader = new TenantOutboxReader($db->snapshot);
        $eventId = '70000000-0000-4000-8000-000000000007';
        $db->store("INSERT INTO public.outbox_messages
            (tenant_id,event_id,event_type,schema_version,resource_type,resource_id,status,attempt_count,created_at,available_at)
            VALUES (7,?,'deposit.confirmed',1,'deposit',42,'PENDING',0,?,?)",
            [$eventId,'2026-09-03T09:00:00-03:00',self::NOW]);
        $read = fn () => $usePage ? $reader->duePage($db->tenant, 0, 1, new DateTimeImmutable(self::NOW))->due[0]
            : $reader->observe($db->tenant, $eventId);
        self::assertSame($eventId, $read()->eventId);
        $db->store('UPDATE public.outbox_messages SET created_at=? WHERE event_id=?', ['2026-09-03T12:00:00.000001Z',$eventId]);
        $this->expectException(UnexpectedValueException::class);
        $read();
    }

    public function test_publisher_pages_through_future_rows_and_rechecks_before_assessing_dispatch(): void
    {
        $db = new OfflineProviderDatabase();
        $reader = new TenantOutboxReader($db->snapshot);
        $asOf = new DateTimeImmutable(self::NOW);
        foreach ([[1,7,'PENDING','2026-09-03T12:00:00.000001Z'], [2,7,'FAILED','2026-09-03T09:00:00-03:00'],
            [3,8,'PENDING',self::NOW], [4,7,'PUBLISHED',self::NOW], [5,7,'DEAD',self::NOW], [6,7,'PENDING',self::NOW]] as [$id,$tenant,$status,$available]) {
            $event = sprintf('70000000-0000-4000-8000-%012d', $id);
            $db->store('INSERT INTO public.outbox_messages
                (id,tenant_id,event_id,event_type,schema_version,resource_type,resource_id,resource_version,status,attempt_count,created_at,available_at,published_at)
                VALUES (?,?,?,\'deposit.confirmed\',1,\'deposit\',42,3,?,0,?,?,?)',
                [$id,$tenant,$event,$status,'2026-09-02T12:00:00Z',$available,$status === 'PUBLISHED' ? self::NOW : null]);
        }
        $one = $reader->duePage($db->tenant, 0, 1, $asOf);
        self::assertSame([], $one->due);
        self::assertSame(1, $one->continueAfterId);
        $two = $reader->duePage($db->tenant, $one->continueAfterId, 1, $asOf);
        self::assertSame(2, $two->continueAfterId);
        [$retry] = $two->due;
        $three = $reader->duePage($db->tenant, $two->continueAfterId, 1, $asOf);
        self::assertNull($three->continueAfterId);
        self::assertCount(1, $three->due);
        self::assertSame(OutboxPublishAssessment::DeliveryUncertain,
            $retry->reviewDispatch($reader->observe($db->tenant, $retry->eventId), $asOf, OutboxDispatchEvidence::OutcomeUnknown, 3));
        $db->store("UPDATE public.outbox_messages SET status='PUBLISHED', published_at=? WHERE id=2", [self::NOW]);
        $fresh = $reader->observe($db->tenant, $retry->eventId);
        self::assertSame(OutboxPublishAssessment::StaleObservation, $retry->reviewDispatch($fresh, $asOf, OutboxDispatchEvidence::AllDispatched, 3));
        $receipt = new OutboxConsumerReceipt('reports', $fresh);
        self::assertSame(OutboxDeliveryDisposition::PreviouslyApplied, $fresh->reviewDelivery('reports',$receipt,null));
        self::assertCount(2, $reader->duePage($db->tenant, 0, 10, $asOf->modify('+1 microsecond'))->due);
        $this->expectException(InvalidArgumentException::class);
        $reader->duePage(TenantId::fromInt(7), 0, 10, $asOf);
    }
}
