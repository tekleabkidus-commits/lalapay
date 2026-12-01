<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Events\OutboxConsumerReceipt;
use App\Kernel\Events\OutboxDeliveryDisposition as Delivery;
use App\Kernel\Events\OutboxPublication;
use App\Kernel\Financial\TenantOutboxReader;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderClaimState as Claim;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderRequestIdentity;
use App\Modules\Idempotency\Infrastructure\Repositories\TenantProviderReplayReader;
use DateTimeImmutable;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\OfflineProviderDatabase;
use UnexpectedValueException;

final class ProviderReplayAndOutboxTest extends TestCase
{
    private OfflineProviderDatabase $db;
    private DateTimeImmutable $now;

    protected function setUp(): void
    {
        $this->db = new OfflineProviderDatabase();
        $this->now = new DateTimeImmutable('2026-09-01T14:00:00Z');
    }

    private function request(int $credential = 32, string $hash = 'intent-hash', string $key = 'opaque'): ProviderRequestIdentity
    {
        return new ProviderRequestIdentity($this->db->context->current(), 3, $credential, 'SESSION_CREATE', $key, $hash, 'P-1');
    }

    public function test_claim_first_in_flight_replay_conflict_and_permanent_binding_after_cache_expiry_and_rotation(): void
    {
        $reader = new TenantProviderReplayReader($this->db->snapshot);
        $request = $this->request();
        $first = $reader->observe($request, $this->now);
        self::assertSame(Claim::NoMatchingRow, $first->claim);
        self::assertNull($first->boundResourceId);
        $claim = "INSERT OR IGNORE INTO public.idempotency_records VALUES (7,'PROVIDER','32',3,32,'SESSION_CREATE','opaque','intent-hash',NULL,NULL,'2026-09-02T00:00:00Z','2026-09-01T00:00:00Z')";
        self::assertSame(1, $this->db->store($claim));
        self::assertSame(0, $this->db->store($claim));
        self::assertSame(Claim::InFlight, $reader->observe($request, $this->now)->claim);
        self::assertSame(Claim::PayloadMismatch, $reader->observe($this->request(hash: 'different'), $this->now)->claim);
        $bind = "INSERT OR IGNORE INTO public.provider_intents VALUES (7,3,'P-1','checkout_session',88)";
        self::assertSame(1, $this->db->store($bind));
        // Simulate a crash after the permanent resource commit but before caching the response.
        $incomplete = $reader->observe($request, $this->now);
        self::assertSame(Claim::InFlight, $incomplete->claim);
        self::assertSame(88, $incomplete->boundResourceId);
        $this->db->store("UPDATE public.idempotency_records SET response_status=201,response_body='{}'");
        $replay = $reader->observe($request, $this->now);
        self::assertSame(Claim::ResponseStatusRecorded, $replay->claim);
        self::assertSame(201, $replay->recordedResponseStatus);
        self::assertSame('checkout_session', $replay->boundResourceType);
        $this->db->store("UPDATE public.idempotency_records SET response_status=422");
        self::assertSame(422, $reader->observe($request, $this->now)->recordedResponseStatus);

        $expired = $reader->observe($request, new DateTimeImmutable('2026-09-02T00:00:00Z'));
        self::assertSame(Claim::Expired, $expired->claim);
        self::assertNull($expired->recordedResponseStatus);
        self::assertSame(88, $expired->boundResourceId);
        $this->db->store('DELETE FROM public.idempotency_records');
        $rotated = $reader->observe($this->request(credential: 33), $this->now);
        self::assertSame(Claim::NoMatchingRow, $rotated->claim);
        self::assertSame(88, $rotated->boundResourceId);
        self::assertSame(0, $this->db->store($bind));
        $this->db->context->clear();
        $this->db->context->bind(8);
        self::assertNull($reader->observe($this->request(), $this->now)->boundResourceId);
        $this->expectException(InvalidArgumentException::class);
        $reader->observe($request, $this->now);
    }

    public function test_cache_key_matching_and_mandatory_storage_are_fail_closed(): void
    {
        $this->db->store("INSERT INTO public.idempotency_records VALUES (7,'PROVIDER','32',3,32,'SESSION_CREATE','OPAQUE','intent-hash',201,'{}','2026-09-02T00:00:00Z','2026-09-01T00:00:00Z')");
        $this->expectException(UnexpectedValueException::class);
        (new TenantProviderReplayReader($this->db->snapshot))->observe($this->request(), $this->now);
    }

    public function test_permanent_intent_lookup_uses_both_integration_and_tenant(): void
    {
        $this->db->store("INSERT INTO public.provider_intents VALUES (7,4,'P-1','withdrawal',44)");
        $this->db->store("INSERT INTO public.provider_intents VALUES (8,3,'P-1','deposit',11)");
        $reader = new TenantProviderReplayReader($this->db->snapshot);
        self::assertNull($reader->observe($this->request(), $this->now)->boundResourceId);
        $this->db->store('DROP TABLE public.provider_intents');
        $this->expectException(\PDOException::class);
        $reader->observe($this->request(), $this->now);
    }

    public function test_publication_is_independent_of_delivery_and_consumer_dedup_is_resource_scoped(): void
    {
        $reader = new TenantOutboxReader($this->db->snapshot);
        $old = '00000000-0000-4000-8000-000000000001';
        $new = '00000000-0000-4000-8000-000000000002';
        $sameVersion = '00000000-0000-4000-8000-000000000003';
        $insert = "INSERT INTO public.outbox_messages (tenant_id,event_id,event_type,resource_type,resource_id,resource_version,schema_version,status,attempt_count,created_at,available_at,published_at) VALUES (7,?,'deposit.confirmed','deposit',8,?,1,'PENDING',0,
            '2026-09-01T12:00:00Z','2026-09-01T14:00:00Z',NULL)";
        foreach ([[$old,1],[$new,2],[$sameVersion,2]] as $values) {
            $this->db->store($insert, $values);
        }
        $pending = $reader->observe($this->db->tenant, $old);
        self::assertNotNull($pending);
        self::assertTrue($pending->dueForPublication($this->now));
        self::assertFalse($pending->dueForPublication($this->now->modify('-1 microsecond')));
        $this->db->store("UPDATE public.outbox_messages SET status='FAILED',attempt_count=1 WHERE event_id=?", [$old]);
        self::assertTrue($reader->observe($this->db->tenant, $old)?->dueForPublication($this->now));
        $this->db->store("UPDATE public.outbox_messages SET status='DEAD' WHERE event_id=?", [$old]);
        self::assertFalse($reader->observe($this->db->tenant, $old)?->dueForPublication($this->now));
        $this->db->store("UPDATE public.outbox_messages SET status='PUBLISHED',published_at='2026-09-01T14:00:00Z'");
        $published = $reader->observe($this->db->tenant, $old);
        $later = $reader->observe($this->db->tenant, $new);
        $peer = $reader->observe($this->db->tenant, $sameVersion);
        self::assertNotNull($published);
        self::assertNotNull($later);
        self::assertNotNull($peer);
        self::assertSame(OutboxPublication::Published, $published->status);
        self::assertFalse($published->dueForPublication($this->now));
        self::assertSame(Delivery::RequiresConsumerGuards, $published->reviewDelivery('reports', null, null));
        $receipt = new OutboxConsumerReceipt('reports', $published);
        self::assertSame(Delivery::PreviouslyApplied, $published->reviewDelivery('reports', $receipt, null));
        $latest = new OutboxConsumerReceipt('reports', $later);
        self::assertSame(Delivery::OlderResourceVersion, $published->reviewDelivery('reports', null, $latest));
        self::assertSame(Delivery::RequiresConsumerGuards, $peer->reviewDelivery('reports', null, $latest));
        self::assertSame(Delivery::PreviouslyApplied, $later->reviewDelivery('reports', null, $latest));
        $this->db->context->clear();
        $this->db->context->bind(8);
        self::assertNull($reader->observe($this->db->context->current(), $old));
        $this->expectException(InvalidArgumentException::class);
        $published->reviewDelivery('notifications', $receipt, null);
    }

    public function test_published_marker_without_timestamp_is_inconsistent(): void
    {
        $id = '00000000-0000-4000-8000-000000000005';
        $this->db->store("INSERT INTO public.outbox_messages (tenant_id,event_id,event_type,resource_type,resource_id,resource_version,schema_version,status,attempt_count,created_at,available_at,published_at) VALUES (7,?,'test','deposit',8,NULL,1,'PUBLISHED',1,
            '2026-09-01T12:00:00Z','2026-09-01T14:00:00Z',NULL)", [$id]);
        $this->expectException(UnexpectedValueException::class);
        (new TenantOutboxReader($this->db->snapshot))->observe($this->db->tenant, $id);
    }
}
