<?php

declare(strict_types=1);

namespace App\Modules\Idempotency\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderClaimState;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderReplayObservation;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderRequestIdentity;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use PDO;
use UnexpectedValueException;

/** Observe both layers in one committed snapshot. A cache miss never permits a second execution. */
final readonly class TenantProviderReplayReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function observe(ProviderRequestIdentity $expected, DateTimeImmutable $asOf): ProviderReplayObservation
    {
        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($expected, $asOf) {
            if ($tenant !== $expected->tenant) {
                throw new InvalidArgumentException('Provider claim observation requires its current tenant binding.');
            }
            $pdo = $db->getPdo();
            [$claim, $status] = self::readClaim($pdo, $expected, $asOf);
            $stmt = $pdo->prepare(<<<'SQL'
                SELECT provider_intent_reference, bound_resource_type, bound_resource_id
                FROM public.provider_intents WHERE tenant_id = ? AND integration_id = ? AND provider_intent_reference = ? LIMIT 2
                SQL);
            $stmt->execute([$tenant->value, $expected->integrationId, $expected->intentReference]);
            $rows = $stmt->fetchAll(PDO::FETCH_ASSOC);
            if ($rows === []) {
                return new ProviderReplayObservation($claim, $status, null, null);
            }
            $row = $rows[0];
            $id = filter_var($row['bound_resource_id'], FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
            if (count($rows) !== 1 || $row['provider_intent_reference'] !== $expected->intentReference
                || !in_array($row['bound_resource_type'], ['checkout_session', 'deposit', 'withdrawal'], true)
                || $id === false || (string) $id !== (string) $row['bound_resource_id']) {
                throw new UnexpectedValueException('Invalid permanent provider intent binding.');
            }
            return new ProviderReplayObservation($claim, $status, $row['bound_resource_type'], $id);
        });
    }

    /** @return array{ProviderClaimState, ?int} */
    private static function readClaim(PDO $pdo, ProviderRequestIdentity $expected, DateTimeImmutable $asOf): array
    {
        $stmt = $pdo->prepare(<<<'SQL'
            SELECT scope_realm, scope_id, integration_id, api_credential_id, operation_type, idempotency_key, request_hash,
                   response_status, CASE WHEN response_body IS NULL THEN 0 ELSE 1 END AS has_body, expires_at, created_at
            FROM public.idempotency_records WHERE tenant_id = ? AND scope_realm = 'PROVIDER'
              AND scope_id = ? AND operation_type = ? AND idempotency_key = ? LIMIT 2
            SQL);
        $stmt->execute($expected->claimLookup());
        $rows = $stmt->fetchAll(PDO::FETCH_ASSOC);
        if ($rows === []) {
            return [ProviderClaimState::NoMatchingRow, null];
        }

        $row = $rows[0];
        if (count($rows) !== 1 || $row['scope_realm'] !== 'PROVIDER' || $row['scope_id'] !== (string) $expected->credentialId
            || ($row['integration_id'] !== null && (string) $row['integration_id'] !== (string) $expected->integrationId)
            || ($row['api_credential_id'] !== null && (string) $row['api_credential_id'] !== (string) $expected->credentialId)
            || $row['operation_type'] !== $expected->operation || !$expected->matchesKey($row['idempotency_key'])
            || !is_string($row['request_hash']) || trim($row['request_hash']) === '') {
            throw new UnexpectedValueException('Ambiguous or inconsistent provider claim identity.');
        }
        $expires = StoredInstant::parse($row['expires_at']);
        $created = StoredInstant::parse($row['created_at']);
        if ($expires <= $created || $asOf < $created) {
            throw new UnexpectedValueException('Invalid provider claim observation time.');
        }
        if ($asOf >= $expires) {
            return [ProviderClaimState::Expired, null];
        }
        if (!hash_equals($expected->requestHash, $row['request_hash'])) {
            return [ProviderClaimState::PayloadMismatch, null];
        }
        if ($row['response_status'] === null && in_array($row['has_body'], [0, '0'], true)) {
            return [ProviderClaimState::InFlight, null];
        }
        $code = filter_var($row['response_status'], FILTER_VALIDATE_INT);
        if ($code === false || $code < 200 || $code > 599 || (string) $row['response_status'] !== (string) $code) {
            throw new UnexpectedValueException('Invalid stored provider response status.');
        }
        return [ProviderClaimState::ResponseStatusRecorded, $code];
    }
}
