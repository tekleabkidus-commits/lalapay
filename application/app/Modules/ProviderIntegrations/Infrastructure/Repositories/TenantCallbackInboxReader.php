<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackFinancialContent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackInboxState;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackProcessingDisposition;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\VerifiedCallbackBody;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use PDO;
use UnexpectedValueException;

/** Observes matching persisted evidence only. Transport authentication and the replay window belong to the adapter. */
final readonly class TenantCallbackInboxReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    /** Compare adapter-normalized, previously authenticated contents to the bound Phase-A facts (INV-020). */
    public function reviewFinancialContent(FinancialProviderIntent $intent, CallbackFinancialContent $expected, string $eventRef,
        string $eventType, string $bodyDigest, CallbackFinancialContent $received): CallbackProcessingDisposition
    {
        $stored = $this->observe($intent->tenant, $intent->integrationId, $eventRef, $eventType, $bodyDigest);
        if ($stored === CallbackInboxState::NoMatchingRow || $stored === CallbackInboxState::InvalidSignatureRecorded) {
            return CallbackProcessingDisposition::Unmatched;
        }
        if ($stored === CallbackInboxState::ContentConflict || !$expected->belongsTo($intent) || !$expected->matches($received)) {
            return CallbackProcessingDisposition::Contradiction;
        }
        return $stored === CallbackInboxState::AwaitingProcessing
            ? CallbackProcessingDisposition::AwaitOwnerFinalityReview : CallbackProcessingDisposition::PreviouslyProcessed;
    }

    public function observeVerified(VerifiedCallbackBody $body, string $eventRef, string $eventType): CallbackInboxState
    {
        return $this->observe($body->tenant, $body->integrationId, $eventRef, $eventType, $body->bodyDigest);
    }

    public function observe(TenantId $owner, int $integrationId, string $eventRef, string $eventType, string $bodyDigest): CallbackInboxState
    {
        if ($integrationId < 1 || trim($eventRef) === '' || trim($eventType) === '' || trim($bodyDigest) === '') {
            throw new InvalidArgumentException('Incomplete expected callback identity.');
        }

        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($owner, $integrationId, $eventRef, $eventType, $bodyDigest) {
            if ($owner !== $tenant) {
                throw new InvalidArgumentException('Callback observation requires its current tenant binding.');
            }
            $stmt = $db->getPdo()->prepare(<<<'SQL'
                SELECT provider_event_ref, event_type, body_digest, signature_valid, received_at, processed_at, processing_result
                FROM public.inbound_provider_callbacks WHERE tenant_id = ? AND integration_id = ? AND provider_event_ref = ? LIMIT 2
                SQL);
            $stmt->execute([$tenant->value, $integrationId, $eventRef]);
            $rows = $stmt->fetchAll(PDO::FETCH_ASSOC);
            if ($rows === []) {
                return CallbackInboxState::NoMatchingRow;
            }
            $row = $rows[0];
            if (count($rows) !== 1 || $row['provider_event_ref'] !== $eventRef) {
                throw new UnexpectedValueException('Ambiguous inbox identity.');
            }
            if (in_array($row['signature_valid'], [false, 0, '0', 'f'], true)) {
                return CallbackInboxState::InvalidSignatureRecorded;
            }
            if (!in_array($row['signature_valid'], [true, 1, '1', 't'], true)) {
                throw new UnexpectedValueException('Invalid stored signature marker.');
            }
            if ($row['event_type'] !== $eventType || !is_string($row['body_digest']) || !hash_equals($bodyDigest, $row['body_digest'])) {
                return CallbackInboxState::ContentConflict;
            }

            $receivedAt = StoredInstant::parse($row['received_at']);
            if ($row['processed_at'] === null && $row['processing_result'] === null) {
                return CallbackInboxState::AwaitingProcessing;
            }
            if (!is_string($row['processing_result']) || trim($row['processing_result']) === '' || StoredInstant::parse($row['processed_at']) < $receivedAt) {
                throw new UnexpectedValueException('Inconsistent callback processing evidence.');
            }
            return match ($row['processing_result']) {
                'MISMATCH' => CallbackInboxState::ContentConflict,
                'SUPERSEDED', 'NO_OP' => CallbackInboxState::Superseded,
                default => CallbackInboxState::ProcessingRecorded,
            };
        });
    }
}
