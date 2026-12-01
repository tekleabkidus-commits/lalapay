<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Modules\FloatLedger\Domain\ValueObjects\ReversibleOriginal;

/** Ledger-side lineage. The case owner compares executed write-offs with this observation. */
final readonly class OriginalReversalEvidence
{
    public function __construct(
        public OriginalReversalStatus $status,
        public ?int $obligationId = null,
        public ?Money $obligationAmount = null,
        public ?int $caseId = null,
        public ?ReversibleOriginal $reversibleOriginal = null,
    ) {}
}
