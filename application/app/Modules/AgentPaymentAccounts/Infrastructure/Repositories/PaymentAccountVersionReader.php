<?php

declare(strict_types=1);

namespace App\Modules\AgentPaymentAccounts\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Clock\Clock;
use App\Kernel\Clock\StoredInstant;
use App\Modules\Agents\Application\Contracts\DepositLifecycleRead;
use App\Modules\Tenancy\Application\Contracts\DepositMethodRead;
use App\Modules\AgentPaymentAccounts\Domain\ValueObjects\AccountApprovalBasis;
use Closure;
use DateTimeImmutable;
use App\Kernel\Tenancy\TenantId;
use App\Modules\AgentPaymentAccounts\Domain\ValueObjects\PaymentAccountVersion;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use LengthException;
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
            $decision = $this->decision($db, $tenant, $agentId, $methodId);
            return $decision !== null && $decision[1] === 'ADMIN_APPROVAL_REQUIRED' ? $decision[0] : null;
        });
    }

    /**
     * Observe the agent lifecycle, adopted method and approved version on one primary snapshot.
     * The owner callback must retrieve version creation and applied policy/approval authority as of the decision.
     * Presence, float and the other assignment guards belong to routing.
     * @param Closure(Connection, PaymentAccountVersion, DateTimeImmutable, string, ?int): ?AccountApprovalBasis $readBasis
     */
    public function depositAccount(
        TenantId $binding, int $agentId, int $methodId, DepositLifecycleRead $agents, DepositMethodRead $methods,
        Closure $readBasis, Clock $clock,
    ): ?PaymentAccountVersion {
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use (
            $binding, $agentId, $methodId, $agents, $methods, $readBasis, $clock
        ): ?PaymentAccountVersion {
            if ($tenant !== $binding || min($agentId, $methodId) < 1 || !$agents->permitsNewDeposit($db, $tenant, $agentId)
                || !$methods->enabledForDeposit($db, $tenant, $methodId)) {
                return null;
            }
            return $this->approvedOnMethod($db, $tenant, $agentId, $methodId, $clock->now(), $readBasis);
        });
    }

    /**
     * Observed account coverage for a lifecycle-eligible agent, using the single-active-per-method baseline.
     * Only proven deposit methods are returned. Presence, float, caps and assignment remain routing concerns.
     * @param Closure(Connection, PaymentAccountVersion, DateTimeImmutable, string, ?int): ?AccountApprovalBasis $readBasis
     * @return list<PaymentAccountVersion>|null Null when the binding or agent lifecycle is unavailable/ineligible.
     */
    public function approvedDepositAccounts(
        TenantId $binding, int $agentId, int $maximumMethods, DepositLifecycleRead $agents,
        DepositMethodRead $methods, Closure $readBasis, Clock $clock,
    ): ?array {
        if ($maximumMethods < 1 || $maximumMethods === PHP_INT_MAX) {
            throw new InvalidArgumentException('Invalid deposit method observation budget.');
        }
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use (
            $binding, $agentId, $maximumMethods, $agents, $methods, $readBasis, $clock
        ): ?array {
            if ($binding !== $tenant || $agentId < 1 || !$agents->permitsNewDeposit($db, $tenant, $agentId)) {
                return null;
            }
            $methodIds = $db->table('public.agent_payment_accounts')->where('tenant_id', $tenant->value)
                ->where('agent_id', $agentId)->where('status', 'ACTIVE')->distinct()->orderBy('payment_method_id')
                ->limit($maximumMethods + 1)->useWritePdo()->pluck('payment_method_id');
            if ($methodIds->count() > $maximumMethods) {
                throw new LengthException('Deposit account coverage exceeds the observation budget.');
            }
            $asOf = $clock->now();
            $versions = [];
            foreach ($methodIds as $id) {
                $methodId = self::id($id);
                if ($methods->enabledForDeposit($db, $tenant, $methodId)) {
                    $version = $this->approvedOnMethod($db, $tenant, $agentId, $methodId, $asOf, $readBasis);
                    if ($version !== null) {
                        $versions[] = $version;
                    }
                }
            }
            return $versions;
        });
    }

    /** @param Closure(Connection, PaymentAccountVersion, DateTimeImmutable, string, ?int): ?AccountApprovalBasis $readBasis */
    private function approvedOnMethod(
        Connection $db, TenantId $tenant, int $agentId, int $methodId, DateTimeImmutable $asOf, Closure $readBasis,
    ): ?PaymentAccountVersion {
        $decision = $this->decision($db, $tenant, $agentId, $methodId);
        if ($decision === null) {
            return null;
        }
        [$version, $mode, $at, $decider] = $decision;
        $created = $db->table('public.agent_payment_account_versions')->where('account_id', $version->accountId)
            ->where('id', $version->versionId)->where('version_no', $version->versionNumber)->useWritePdo()->value('created_at');
        $createdAt = StoredInstant::tryParse($created);
        if ($createdAt === null || $at < $createdAt || $at > $asOf) {
            return null;
        }
        $basis = $readBasis($db, $version, $at, $mode, $decider);
        return $basis?->matches($version, $at, $mode, $decider) === true ? $version : null;
    }

    /** @return array{PaymentAccountVersion, string, DateTimeImmutable, ?int}|null */
    private function decision(Connection $db, TenantId $tenant, int $agentId, int $methodId): ?array
    {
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
        if (count($decisions) !== 1 || $decisions[0]->status !== 'APPROVED'
            || !in_array($decisions[0]->mode_applied, ['ADMIN_APPROVAL_REQUIRED', 'AUTO_APPROVE'], true)) {
            return null;
        }
        $at = StoredInstant::tryParse($decisions[0]->decided_at);
        $decider = $decisions[0]->decided_by === null ? null : self::id($decisions[0]->decided_by);
        if ($at === null || ($decider === null && $decisions[0]->mode_applied === 'ADMIN_APPROVAL_REQUIRED')) {
            return null;
        }
        return [new PaymentAccountVersion($tenant, $agentId, $methodId, $account, $version, self::id($row->version_no)),
            $decisions[0]->mode_applied, $at, $decider];
    }

    private static function id(mixed $value): int
    {
        if ((!is_int($value) && !is_string($value)) || (int) $value < 1 || (string) (int) $value !== (string) $value) {
            throw new UnexpectedValueException('Invalid stored payment account metadata.');
        }
        return (int) $value;
    }
}
