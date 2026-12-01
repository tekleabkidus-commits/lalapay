<?php

declare(strict_types=1);

namespace App\Modules\Iframe\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use Closure;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use stdClass;

/** Read the single player-visible transaction of a previously resolved session (domains/18 §§2,6, api/06). */
final readonly class CheckoutStatusReader
{
    /**
     * @param Closure(Connection, TenantId, int): (?array<int, stdClass>) $deposits
     * @param Closure(Connection, TenantId, int): (?array<int, stdClass>) $withdrawals
     */
    public function __construct(
        private TenantReadSnapshot $snapshot,
        private Closure $deposits,
        private Closure $withdrawals,
    ) {}

    /** @return array{direction: string, status: string, requested: string, currency: string}|null */
    public function observe(int $sessionId, string $sessionHash, DateTimeImmutable $at): ?array
    {
        if ($sessionId < 1 || $sessionHash === '') {
            return null;
        }
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($sessionId, $sessionHash, $at): ?array {
            $sessions = $db->select(<<<'SQL'
                SELECT id, tenant_id, integration_id, player_ref_id, direction, status, currency, created_at, expires_at
                FROM public.checkout_sessions WHERE tenant_id = ? AND id = ? AND session_token_hash = ? LIMIT 2
                SQL, [$tenant->value, $sessionId, $sessionHash], false);
            $s = count($sessions) === 1 ? $sessions[0] : null;
            if (!$s || (string) $s->id !== (string) $sessionId || (string) $s->tenant_id !== (string) $tenant->value
                || filter_var($s->integration_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false
                || filter_var($s->player_ref_id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]) === false
                || $s->status !== 'CONSUMED' || $s->currency !== 'ETB'
                || !in_array($s->direction, ['DEPOSIT', 'WITHDRAWAL'], true)) {
                return null;
            }
            $start = StoredInstant::tryParse($s->created_at);
            $end = StoredInstant::tryParse($s->expires_at);
            if (!$start || !$end || $at < $start || $at >= $end) {
                return null;
            }

            // Count both transaction families. A mismatched owner, duplicate or opposite-direction row fails closed.
            $deposits = ($this->deposits)($db, $tenant, $sessionId);
            $withdrawals = ($this->withdrawals)($db, $tenant, $sessionId);
            if ($deposits === null || $withdrawals === null) {
                return null;
            }
            $transactions = [...$deposits, ...$withdrawals];
            $row = count($transactions) === 1 ? $transactions[0] : null;
            if (!$row || $row->direction !== $s->direction || $row->currency !== $s->currency
                || (string) $row->tenant_id !== (string) $s->tenant_id
                || (string) $row->player_ref_id !== (string) $s->player_ref_id
                || (string) $row->integration_id !== (string) $s->integration_id) {
                return null;
            }
            $created = StoredInstant::tryParse($row->created_at);
            $updated = StoredInstant::tryParse($row->updated_at);
            if (!$created || !$updated || $created < $start || $updated < $created || $updated > $at) {
                return null;
            }
            return self::projection($row);
        });
    }

    /** @return array{direction: string, status: string, requested: string, currency: string}|null */
    private static function projection(stdClass $row): ?array
    {
        if (!is_string($row->amount) || $row->amount === '0.00' || preg_match('/\A(?:0|[1-9]\d{0,15})\.\d{2}\z/', $row->amount) !== 1) {
            return null;
        }
        $status = $row->direction === 'DEPOSIT' ? match ($row->status) {
            'PROVIDER_CREDIT_PENDING', 'RECOVERY_PENDING' => 'confirming',
            // The immutable account snapshot and its reveal authority are additional owners.
            'AWAITING_PAYMENT' => 'instructionsUnavailable',
            default => null,
        } : match ($row->status) {
            'HOLD_PENDING' => 'holdPending',
            'PROCESSING', 'FROZEN_FOR_REVIEW', 'RECOVERY_PENDING' => 'processing',
            default => null,
        };
        return $status === null ? null : ['direction' => $row->direction, 'status' => $status,
            'requested' => $row->amount, 'currency' => 'ETB'];
    }
}
