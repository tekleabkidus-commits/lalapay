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
     * @param null|Closure(Connection,TenantId,int,stdClass,DateTimeImmutable):(?array{credited:string,method:string}) $depositReceipt
     * @param null|Closure(Connection,TenantId,int,stdClass,DateTimeImmutable):(?array{status:string,publicReference?:string,submittedAt?:string}) $depositWindow
     * @param null|Closure(Connection,TenantId,int,stdClass,DateTimeImmutable):(?array{status:string,destinationSuffix?:string,category?:string}) $withdrawalOutcome
     */
    public function __construct(
        private TenantReadSnapshot $snapshot,
        private Closure $deposits,
        private Closure $withdrawals,
        private ?Closure $depositReceipt = null,
        private ?Closure $depositWindow = null,
        private ?Closure $withdrawalOutcome = null,
    ) {}

    /** @return array{direction: string, status: string, requested: string, currency: string, credited?:string, method?:string, publicReference?:string, submittedAt?:string,destinationSuffix?:string,category?:string}|null */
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
            if (!is_string($row->amount) || $row->amount === '0.00' || preg_match('/\A(?:0|[1-9]\d{0,15})\.\d{2}\z/', $row->amount) !== 1) {
                return null;
            }
            if ($row->direction === 'DEPOSIT' && $row->status === 'CONFIRMED' && $this->depositReceipt !== null) {
                $receipt = ($this->depositReceipt)($db, $tenant, $sessionId, $row, $at);
                return $receipt === null ? null : ['direction'=>'DEPOSIT', 'status'=>'confirmed', 'requested'=>$row->amount,
                    'currency'=>$row->currency, 'credited'=>$receipt['credited'], 'method'=>$receipt['method']];
            }
            if ($row->direction === 'DEPOSIT' && in_array($row->status,['PAYMENT_SUBMITTED','PAYMENT_NOT_FOUND','EXPIRED'],true)
                && $this->depositWindow !== null) {
                $window = ($this->depositWindow)($db,$tenant,$sessionId,$row,$at);
                return $window === null ? null : ['direction'=>'DEPOSIT','requested'=>$row->amount,'currency'=>$row->currency,...$window];
            }
            if ($row->direction === 'WITHDRAWAL' && $this->withdrawalOutcome !== null) {
                $outcome = ($this->withdrawalOutcome)($db, $tenant, $sessionId, $row, $at);
                return $outcome === null ? null : ['direction'=>'WITHDRAWAL', 'requested'=>$row->amount, 'currency'=>$row->currency, ...$outcome];
            }
            return self::projection($row);
        });
    }

    /** @return array{direction: string, status: string, requested: string, currency: string}|null */
    private static function projection(stdClass $row): ?array
    {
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
