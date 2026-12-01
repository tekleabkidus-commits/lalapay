<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\PendingCallbackReceipt;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Recover already-received work after a crash between the inbox commit and asynchronous processing. */
final readonly class TenantCallbackRecoveryScan
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    /** @return list<PendingCallbackReceipt> Continue from the last returned ID; begin each new sweep at zero. */
    public function pending(TenantId $owner, int $integrationId, int $afterId, int $limit): array
    {
        if ($integrationId < 1 || $afterId < 0 || $limit < 1) {
            throw new InvalidArgumentException('Invalid callback recovery scope or budget.');
        }
        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($owner, $integrationId, $afterId, $limit) {
            if ($owner !== $tenant) {
                throw new InvalidArgumentException('Callback recovery requires its current tenant binding.');
            }
            $rows = $db->select(<<<'SQL'
                SELECT id, provider_event_ref, event_type, body_digest, received_at
                FROM public.inbound_provider_callbacks WHERE tenant_id = ? AND integration_id = ?
                  AND id > ? AND signature_valid = TRUE AND processed_at IS NULL AND processing_result IS NULL
                ORDER BY id LIMIT ?
                SQL, [$owner->value, $integrationId, $afterId, $limit], false);
            $pending = [];
            foreach ($rows as $row) {
                $receipt = self::receipt($owner, $integrationId, $row);
                if ($receipt->inboxId <= $afterId) {
                    throw new UnexpectedValueException('Ambiguous inbox row identity.');
                }
                $pending[] = $receipt;
                $afterId = $receipt->inboxId;
            }
            return $pending;
        });
    }

    /** Re-read the expected immutable event and pending markers before an owning worker may attempt a CAS. */
    public function stillPending(PendingCallbackReceipt $expected): bool
    {
        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($expected) {
            if ($expected->tenant !== $tenant) {
                throw new InvalidArgumentException('Callback recovery requires its current tenant binding.');
            }
            $rows = $db->select(<<<'SQL'
                SELECT id, provider_event_ref, event_type, body_digest, received_at
                FROM public.inbound_provider_callbacks WHERE tenant_id = ? AND integration_id = ?
                  AND id = ? AND signature_valid = TRUE AND processed_at IS NULL AND processing_result IS NULL LIMIT 2
                SQL, [$tenant->value, $expected->integrationId, $expected->inboxId], false);
            return count($rows) === 1 && $expected->matches(self::receipt($tenant, $expected->integrationId, $rows[0]));
        });
    }

    private static function receipt(TenantId $tenant, int $integrationId, \stdClass $row): PendingCallbackReceipt
    {
        $id = filter_var($row->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
        if ($id === false || (string) $id !== (string) $row->id
            || !is_string($row->provider_event_ref) || trim($row->provider_event_ref) === ''
            || !is_string($row->event_type) || trim($row->event_type) === ''
            || !is_string($row->body_digest) || trim($row->body_digest) === '') {
            throw new UnexpectedValueException('Invalid pending callback identity.');
        }
        return new PendingCallbackReceipt($tenant, $integrationId, $id, $row->provider_event_ref, $row->event_type,
            $row->body_digest, StoredInstant::parse($row->received_at));
    }
}
