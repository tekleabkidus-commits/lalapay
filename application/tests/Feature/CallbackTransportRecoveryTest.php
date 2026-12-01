<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Secrets\EnvironmentPlane;
use App\Kernel\Secrets\InMemoryLocalSecretStore;
use App\Kernel\Secrets\SecretAccessAuditor;
use App\Kernel\Secrets\SecretAccessContext;
use App\Kernel\Secrets\SecretNamespacePolicy;
use App\Kernel\Secrets\SecretReference;
use App\Kernel\Secrets\SecretResolver;
use App\Kernel\Secrets\SecretUnavailableException;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackAcknowledgementEvidence as Ack;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackAckSemantics;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackInboxState;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackTransportRejection as Rejected;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\VerifiedCallbackBody;
use App\Modules\ProviderIntegrations\Infrastructure\Adapters\CallbackHmacVerifier;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantCallbackInboxReader;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantCallbackRecoveryScan;
use DateTimeImmutable;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\FakeCallbackSigningFormat;
use Tests\Fixtures\Provider\OfflineCallbackReceiver;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

final class CallbackTransportRecoveryTest extends TestCase
{
    private const NOW = '2026-09-02T12:00:00.000000Z';
    private const RAW = '{"event":"fixture-1","type":"credit", "amount":"10.01"}';
    private OfflineProviderDatabase $db;
    private CallbackHmacVerifier $verifier;
    private SecretAccessContext $access;
    private OfflineCallbackReceiver $receiver;
    private FakeCallbackSigningFormat $format;
    private object $auditor;
    private string $currentMaterial;
    private string $previousMaterial;

    protected function setUp(): void
    {
        $this->db = new OfflineProviderDatabase();
        $this->format = new FakeCallbackSigningFormat();
        $this->access = new SecretAccessContext('callback-fixture', 'test-correlation');
        $this->currentMaterial = hash('sha256', self::class.'current', true);
        $this->previousMaterial = hash('sha256', self::class.'retiring', true);
        $current = SecretReference::fromString('secret://local/provider/synthetic/current');
        $previous = SecretReference::fromString('secret://local/provider/synthetic/retiring');
        $this->auditor = new class implements SecretAccessAuditor {
            public array $records = [];
            public bool $fail = false;
            public function record(array $metadata): void
            {
                if ($this->fail) {
                    throw new \RuntimeException('fixture unavailable');
                }
                $this->records[] = $metadata;
            }
        };
        $resolver = new SecretResolver(new InMemoryLocalSecretStore(EnvironmentPlane::Local,
            [(string)$current => $this->currentMaterial, (string)$previous => $this->previousMaterial]),
            $this->auditor, new SecretNamespacePolicy(EnvironmentPlane::Local, ['provider']));
        $this->verifier = new CallbackHmacVerifier($this->db->context, $this->db->tenant, 3, $this->format, $resolver, $current,
            previousKey: $previous, overlapStart: new DateTimeImmutable(self::NOW),
            overlapEnd: new DateTimeImmutable('2026-09-02T13:00:00Z'));
        $this->receiver = new OfflineCallbackReceiver($this->db, 3, $this->verifier, $this->access);
    }

    private function signature(string $raw, string $timestamp, string $material): string
    {
        return hash_hmac('sha256', $this->format->signedBytes($raw, $timestamp), $material);
    }

    private function verify(string $raw, string $timestamp, string $signature, string $received = self::NOW): VerifiedCallbackBody|Rejected
    {
        return $this->verifier->verify($this->db->tenant, 3, $this->access, new DateTimeImmutable($received), $raw, $timestamp, $signature);
    }

    public function test_signature_and_timestamp_tampering_cannot_produce_a_verified_body(): void
    {
        $mac = $this->signature(self::RAW, self::NOW, $this->currentMaterial);
        self::assertSame(Rejected::InvalidSignature, $this->verify(str_replace(', ', ',', self::RAW), self::NOW, $mac));
        self::assertSame(Rejected::InvalidSignature, $this->verify(self::RAW, '2026-09-02T12:00:01Z', $mac));
        self::assertSame(Rejected::InvalidSignature, $this->verify(self::RAW, self::NOW, str_repeat('00', 32)));
        self::assertSame(Rejected::InvalidSignature, $this->verify(self::RAW, self::NOW, 'malformed'));
        foreach (['2026-09-02T11:54:59.999999Z', '2026-09-02T12:05:00.000001Z', 'unparseable'] as $timestamp) {
            self::assertSame(Rejected::InvalidTimestamp, $this->verify(self::RAW, $timestamp, $this->signature(self::RAW, $timestamp, $this->currentMaterial)));
        }
        foreach (['2026-09-02T11:55:00Z', '2026-09-02T12:05:00Z'] as $timestamp) {
            $verified = $this->verify(self::RAW, $timestamp, $this->signature(self::RAW, $timestamp, $this->currentMaterial));
            self::assertInstanceOf(VerifiedCallbackBody::class, $verified);
            self::assertSame(hash('sha256', self::RAW), $verified->bodyDigest);
        }
        $now = new DateTimeImmutable(self::NOW);
        self::assertSame(Rejected::InvalidSignature, $this->receiver->capture(str_replace(', ', ',', self::RAW), self::NOW, $mac, $now));
        $old = '2026-09-02T11:54:59Z';
        self::assertSame(Rejected::InvalidTimestamp, $this->receiver->capture(self::RAW, $old, $this->signature(self::RAW, $old, $this->currentMaterial), $now));
        foreach (['unparseable','{"event":1,"type":"credit"}','{"event":" ","type":"credit"}'] as $malformed) {
            self::assertSame(Rejected::UnparseableBody, $this->receiver->capture($malformed, self::NOW, $this->signature($malformed, self::NOW, $this->currentMaterial), $now));
        }
        self::assertSame(0, $this->db->pdo->query('SELECT count(*) FROM public.inbound_provider_callbacks')->fetchColumn());
    }

    public function test_retiring_key_is_eligible_only_at_receipt_during_configured_overlap(): void
    {
        foreach (['2026-09-02T11:59:59.999999Z' => false, self::NOW => true, '2026-09-02T12:59:59.999999Z' => true,
            '2026-09-02T13:00:00Z' => false] as $received => $eligible) {
            $at = $this->verify(self::RAW, $received, $this->signature(self::RAW, $received, $this->previousMaterial), $received);
            self::assertSame($eligible, $at instanceof VerifiedCallbackBody);
        }
        self::assertCount(6, $this->auditor->records);
        self::assertSame(['plane','namespace','reference_sha256','consumer','correlation_id','outcome'], array_keys($this->auditor->records[0]));
    }

    public function test_current_context_and_integration_are_required_before_any_secret_read(): void
    {
        foreach ([[TenantId::fromInt(7), 3], [$this->db->tenant, 4]] as [$scope, $integration]) {
            try {
                $this->verifier->verify($scope, $integration, $this->access, new DateTimeImmutable(self::NOW), self::RAW, self::NOW, '');
                self::fail('Foreign verification scope was accepted.');
            } catch (InvalidArgumentException) {
                self::assertCount(0, $this->auditor->records);
            }
        }
        $this->auditor->fail = true;
        $this->expectException(SecretUnavailableException::class);
        $this->verify(self::RAW, self::NOW, $this->signature(self::RAW, self::NOW, $this->currentMaterial));
    }

    public function test_verifier_cannot_use_an_expired_binding_even_for_the_same_tenant_number(): void
    {
        $this->db->context->clear();
        $this->db->context->bind(7);
        try {
            $this->verify(self::RAW, self::NOW, $this->signature(self::RAW, self::NOW, $this->currentMaterial));
            self::fail('Previous tenant binding was reused.');
        } catch (\LogicException) {
            self::assertCount(0, $this->auditor->records);
        }
    }

    public function test_no_ack_evidence_is_returned_from_an_uncommitted_outer_transaction(): void
    {
        $this->db->pdo->beginTransaction();
        try {
            $this->expectException(\LogicException::class);
            $this->receiver->capture(self::RAW, self::NOW, $this->signature(self::RAW, self::NOW, $this->currentMaterial), new DateTimeImmutable(self::NOW));
        } finally {
            $this->db->pdo->rollBack();
        }
    }

    public function test_re_signed_duplicate_and_post_ack_crash_recover_one_original_pending_receipt(): void
    {
        $reader = new TenantCallbackInboxReader($this->db->snapshot);
        $scan = new TenantCallbackRecoveryScan($this->db->snapshot);
        $body = $this->verify(self::RAW, self::NOW, $this->signature(self::RAW, self::NOW, $this->currentMaterial));
        self::assertInstanceOf(VerifiedCallbackBody::class, $body);
        $event = json_decode(self::RAW, true, flags: JSON_THROW_ON_ERROR);
        self::assertSame(CallbackInboxState::NoMatchingRow, $reader->observeVerified($body, $event['event'], $event['type']));
        $receipt = $this->receiver->capture(self::RAW, self::NOW, $this->signature(self::RAW, self::NOW, $this->currentMaterial), new DateTimeImmutable(self::NOW));
        self::assertTrue($receipt['inserted']);
        $state = $receipt['state'];
        self::assertSame(Ack::ReceivedOnly, Ack::assess($state, CallbackAckSemantics::ReceivedOnly));
        self::assertSame(Ack::NeedsAdapterFinalityContract, Ack::assess($state, CallbackAckSemantics::FinancialFinality));

        $later = '2026-09-02T12:00:03Z';
        $replay = $this->verify(self::RAW, $later, $this->signature(self::RAW, $later, $this->previousMaterial), $later);
        self::assertInstanceOf(VerifiedCallbackBody::class, $replay);
        $repeat = $this->receiver->capture(self::RAW, $later, $this->signature(self::RAW, $later, $this->previousMaterial), new DateTimeImmutable($later));
        self::assertSame(['inserted'=>false,'state'=>CallbackInboxState::AwaitingProcessing], $repeat);
        self::assertSame(CallbackInboxState::AwaitingProcessing, $reader->observeVerified($replay, $event['event'], $event['type']));
        $otherRaw = str_replace('10.01', '10.02', self::RAW);
        $conflict = $this->verify($otherRaw, $later, $this->signature($otherRaw, $later, $this->currentMaterial), $later);
        self::assertInstanceOf(VerifiedCallbackBody::class, $conflict);
        $changed = $this->receiver->capture($otherRaw, $later, $this->signature($otherRaw, $later, $this->currentMaterial), new DateTimeImmutable($later));
        self::assertSame(['inserted'=>false,'state'=>CallbackInboxState::ContentConflict], $changed);
        self::assertSame(1, $this->db->pdo->query('SELECT count(*) FROM public.inbound_provider_callbacks')->fetchColumn());
        self::assertSame(CallbackInboxState::ContentConflict, $reader->observeVerified($conflict, $event['event'], $event['type']));

        // Crash immediately after transport acknowledgement: a fresh read can see the committed receipt.
        [$pending] = $scan->pending($this->db->tenant, 3, 0, 5);
        self::assertTrue($scan->stillPending($pending));
        $this->db->store('UPDATE public.inbound_provider_callbacks SET processed_at=?, processing_result=? WHERE id=?', [$later,'SUPERSEDED',$pending->inboxId]);
        self::assertFalse($scan->stillPending($pending));
        self::assertSame([], $scan->pending($this->db->tenant, 3, 0, 5));
        self::assertSame(CallbackInboxState::Superseded, $reader->observeVerified($replay, $event['event'], $event['type']));
    }
}
