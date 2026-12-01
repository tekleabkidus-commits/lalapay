<?php

declare(strict_types=1);

namespace App\Modules\Deposits\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Database\Connection;
use InvalidArgumentException;

/** A bounded inventory of the two player-payment states on deposits assigned to the selected agent. */
final readonly class AgentPendingDepositReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    /** @return list<array{reference:string,status:string,requested:string,assignedAt:string}>|null */
    public function read(int $agentId, DateTimeImmutable $asOf, int $maximum): ?array
    {
        if ($agentId < 1 || $maximum < 1 || $maximum === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected a bound agent and positive assignment budget.');
        }
        return $this->snapshot->run(static function (Connection $db,TenantId $tenant) use ($agentId,$asOf,$maximum) {
            $rows = $db->select(<<<'SQL'
                SELECT a.deposit_id,a.assigned_at,d.reference,d.status,d.currency,d.requested_amount,d.created_at,d.updated_at,d.expiry_at,
                    s.deposit_id AS submitted_deposit,s.submitted_at,s.external_ref_id,
                    (SELECT COUNT(*) FROM public.deposit_assignments other
                     WHERE other.tenant_id=a.tenant_id AND other.deposit_id=a.deposit_id) AS bindings
                FROM public.deposit_assignments a LEFT JOIN public.deposit_requests d
                    ON d.tenant_id=a.tenant_id AND d.id=a.deposit_id
                LEFT JOIN public.deposit_payment_submissions s ON s.tenant_id=a.tenant_id AND s.deposit_id=a.deposit_id
                WHERE a.tenant_id=? AND a.agent_id=? AND (d.status IS NULL OR d.status NOT IN
                    ('AGENT_ASSIGNED','EXPIRED','PAYMENT_NOT_FOUND','PROVIDER_CREDIT_PENDING','RECOVERY_PENDING','FAILED_PROVIDER','CONFIRMED'))
                ORDER BY a.deposit_id LIMIT ?
                SQL, [$tenant->value,$agentId,$maximum + 1], false);
            if (count($rows) > $maximum) {
                return null;
            }
            $work = [];
            foreach ($rows as $row) {
                if ((string) $row->bindings !== '1' || !is_string($row->status) || !is_string($row->reference)) {
                    return null;
                }
                $assigned = StoredInstant::tryParse($row->assigned_at);
                $created = StoredInstant::tryParse($row->created_at);
                $updated = StoredInstant::tryParse($row->updated_at);
                $expiry = StoredInstant::tryParse($row->expiry_at);
                $submitted = StoredInstant::tryParse($row->submitted_at);
                if (!in_array($row->status, ['AWAITING_PAYMENT','PAYMENT_SUBMITTED'], true) || $row->currency !== 'ETB'
                    || !$created || !$assigned || !$updated || !$expiry || $expiry <= $assigned || $assigned < $created || $updated < $assigned || $updated > $asOf
                    || ($row->status === 'AWAITING_PAYMENT' && ($row->submitted_deposit !== null || $asOf >= $expiry))
                    || ($row->status === 'PAYMENT_SUBMITTED' && (!$submitted || $submitted < $assigned || $submitted >= $expiry
                        || $submitted > $updated || filter_var($row->external_ref_id, FILTER_VALIDATE_INT, ['options'=>['min_range'=>1]]) === false))
                    || preg_match('/\ADP-[0-7][0-9A-HJKMNP-TV-Z]{25}\z/', $row->reference) !== 1
                    || isset($work[$row->reference]) || !is_string($row->requested_amount) || $row->requested_amount === '0.00'
                    || preg_match('/\A(?:0|[1-9]\d{0,15})\.\d{2}\z/', $row->requested_amount) !== 1) {
                    return null;
                }
                $work[$row->reference] = ['reference'=>$row->reference, 'status'=>$row->status, 'requested'=>$row->requested_amount,
                    'assignedAt'=>$assigned->setTimezone(new DateTimeZone('UTC'))->format('Y-m-d\TH:i:s.u\Z')];
            }
            return array_values($work);
        });
    }
}
