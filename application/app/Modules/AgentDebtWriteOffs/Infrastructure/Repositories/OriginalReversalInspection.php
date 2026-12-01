<?php

declare(strict_types=1);

namespace App\Modules\AgentDebtWriteOffs\Infrastructure\Repositories;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalReader;
use App\Modules\FloatLedger\Application\Contracts\OriginalReversalStatus as Status;
use Illuminate\Database\Connection;
use InvalidArgumentException;

/** Verifies persisted reversal/obligation/case linkage. Policy and approval evidence have separate owners. */
final readonly class OriginalReversalInspection
{
    public function __construct(private TenantReadSnapshot $snapshot, private OriginalReversalReader $ledger) {}

    public function inspect(int $accountId, int $originalId): Status
    {
        return $this->snapshot->run(function (Connection $db, TenantId $tenant) use ($accountId, $originalId): Status {
            $evidence = $this->ledger->read($db, $tenant, $accountId, $originalId);
            if ($evidence->status === Status::Inconsistent) {
                return Status::Inconsistent;
            }
            // Check both directions, including an executed case attached to the wrong original.
            $cases = $db->select(<<<'SQL'
                SELECT id, pending_reversal_id, float_account_id, original_ledger_entry_id, currency, amount, executed_at
                FROM public.debt_write_off_cases
                WHERE tenant_id = ? AND status = 'EXECUTED'
                  AND ((float_account_id = ? AND original_ledger_entry_id = ?) OR pending_reversal_id = ? OR id = ?)
                LIMIT 2
                SQL, [$tenant->value, $accountId, $originalId, $evidence->obligationId, $evidence->caseId], false);
            if ($evidence->status !== Status::WrittenOff) {
                return $cases === [] ? $evidence->status : Status::Inconsistent;
            }
            if (count($cases) !== 1) {
                return Status::Inconsistent;
            }
            $case = $cases[0];
            try {
                $amount = Money::fromWire(['currency' => $case->currency, 'amount' => $case->amount]);
            } catch (InvalidArgumentException) {
                return Status::Inconsistent;
            }
            return (string) $case->id === (string) $evidence->caseId && $case->executed_at !== null
                && (string) $case->original_ledger_entry_id === (string) $originalId
                && (string) $case->float_account_id === (string) $accountId
                && (string) $case->pending_reversal_id === (string) $evidence->obligationId
                && $evidence->obligationAmount?->equals($amount) ? Status::WrittenOff : Status::Inconsistent;
        });
    }
}
