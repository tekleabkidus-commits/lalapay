<?php

declare(strict_types=1);

namespace Tests\Fixtures\Provider;

use App\Kernel\Secrets\SecretAccessContext;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackInboxState;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackTransportRejection;
use App\Modules\ProviderIntegrations\Infrastructure\Adapters\CallbackHmacVerifier;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantCallbackInboxReader;
use DateTimeImmutable;
use JsonException;
use LogicException;

/** The test harness owns an isolated SQLite database and a synthetic JSON adapter. It sends no acknowledgement or jobs. */
final readonly class OfflineCallbackReceiver
{
    public function __construct(
        private OfflineProviderDatabase $db,
        private int $integrationId,
        private CallbackHmacVerifier $verifier,
        private SecretAccessContext $access,
    ) {}

    /** @return CallbackTransportRejection|array{inserted: bool, state: CallbackInboxState} */
    public function capture(#[\SensitiveParameter] string $raw, string $timestamp,
        #[\SensitiveParameter] string $signature, DateTimeImmutable $receivedAt): CallbackTransportRejection|array
    {
        if ($this->db->pdo->inTransaction() || $this->db->connection->transactionLevel() !== 0) {
            throw new LogicException('Offline callback capture requires its own committed receipt.');
        }
        $body = $this->verifier->verify($this->db->tenant, $this->integrationId, $this->access, $receivedAt, $raw, $timestamp, $signature);
        if ($body instanceof CallbackTransportRejection) {
            return $body;
        }
        try {
            $event = json_decode($raw, true, flags: JSON_THROW_ON_ERROR);
        } catch (JsonException) {
            return CallbackTransportRejection::UnparseableBody;
        }
        if (!is_array($event) || !is_string($event['event'] ?? null) || trim($event['event']) === ''
            || !is_string($event['type'] ?? null) || trim($event['type']) === '') {
            return CallbackTransportRejection::UnparseableBody;
        }
        // An autocommitted insert or constraint conflict precedes the fresh read of this exact digest.
        $inserted = $this->db->store(<<<'SQL'
            INSERT INTO public.inbound_provider_callbacks
                (tenant_id,integration_id,provider_event_ref,event_type,body_digest,signature_valid,received_at)
                VALUES (?,?,?,?,?,1,?) ON CONFLICT (integration_id,provider_event_ref) DO NOTHING
            SQL, [$body->tenant->value,$this->integrationId,$event['event'],$event['type'],$body->bodyDigest,$receivedAt->format('Y-m-d\TH:i:s.uP')]);
        $reader = new TenantCallbackInboxReader($this->db->snapshot);
        return ['inserted' => $inserted === 1, 'state' => $reader->observeVerified($body, $event['event'], $event['type'])];
    }
}
