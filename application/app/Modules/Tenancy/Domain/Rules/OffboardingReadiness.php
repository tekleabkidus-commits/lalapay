<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\Rules;

use App\Kernel\Tenancy\TenantId;

/** Entry into OFFBOARDING requires verified dispositions. Policy approval alone does not settle a debt. */
final readonly class OffboardingReadiness
{
    public function __construct(
        public TenantId $tenant,
        private ?int $undispositionedNonterminalTransactions,
        private ?int $unresolvedPendingReversals,
        private ?int $undocumentedFloatResiduals,
        private bool $permittedExportsDelivered,
        private bool $retentionPlanConfirmed,
    ) {}

    /** @return list<string> */
    public function outstanding(): array
    {
        $checks = [
            'nonterminal_transactions' => $this->undispositionedNonterminalTransactions === 0,
            'pending_reversals' => $this->unresolvedPendingReversals === 0,
            'float_residuals' => $this->undocumentedFloatResiduals === 0,
            'exports_delivered' => $this->permittedExportsDelivered,
            'retention_plan' => $this->retentionPlanConfirmed,
        ];

        return array_keys(array_filter($checks, static fn (bool $ready): bool => !$ready));
    }
}
