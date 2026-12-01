<?php

declare(strict_types=1);

namespace App\Modules\AgentPaymentAccounts\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\AgentPaymentAccounts\Domain\ValueObjects\PaymentAccountVersion;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** Observe the baseline single-active selection with a recorded manual decision (database/06 §7). */
final readonly class PaymentAccountVersionReader
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function manualActiveVersion(int $agentId, int $methodId): ?PaymentAccountVersion
    {
        if ($agentId < 1 || $methodId < 1) {
            throw new InvalidArgumentException('Expected positive agent and payment method IDs.');
        }

        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($agentId, $methodId): ?PaymentAccountVersion {
            // Find all active candidates before filtering their evidence. An invalid second active row
            // cannot disappear behind an approval or version join.
            $rows = $db->select(<<<'SQL'
                SELECT a.id AS account_id, v.id AS version_id, v.version_no,
                       (SELECT COUNT(*) FROM public.agent_payment_accounts owner WHERE owner.id = a.id) AS owner_count,
                       (SELECT COUNT(*) FROM public.agent_payment_account_versions n
                         WHERE n.account_id = a.id AND n.version_no >= v.version_no) AS latest_count
                FROM public.agent_payment_accounts a
                LEFT JOIN public.agent_payment_account_versions v ON v.account_id = a.id AND v.id = a.current_version_id
                WHERE a.tenant_id = ? AND a.agent_id = ? AND a.payment_method_id = ? AND a.status = 'ACTIVE'
                LIMIT 2
                SQL, [$tenant->value, $agentId, $methodId], false);
            if (count($rows) !== 1) {
                return null;
            }
            $row = $rows[0];
            if ($row->version_id === null || (string) $row->owner_count !== '1' || (string) $row->latest_count !== '1') {
                return null;
            }
            $account = self::id($row->account_id);
            $version = self::id($row->version_id);
            $decisions = $db->select(<<<'SQL'
                SELECT mode_applied, status, decided_by, decided_at
                FROM public.agent_payment_account_approvals
                WHERE tenant_id = ? AND account_id = ? AND requested_version_id = ?
                LIMIT 2
                SQL, [$tenant->value, $account, $version], false);
            if (count($decisions) !== 1 || $decisions[0]->mode_applied !== 'ADMIN_APPROVAL_REQUIRED'
                || $decisions[0]->status !== 'APPROVED' || $decisions[0]->decided_by === null
                || $decisions[0]->decided_at === null) {
                return null;
            }
            self::id($decisions[0]->decided_by);
            return new PaymentAccountVersion($tenant, $agentId, $methodId, $account, $version, self::id($row->version_no));
        });
    }

    private static function id(mixed $value): int
    {
        if ((!is_int($value) && !is_string($value)) || (int) $value < 1 || (string) (int) $value !== (string) $value) {
            throw new UnexpectedValueException('Invalid stored payment account metadata.');
        }
        return (int) $value;
    }
}
