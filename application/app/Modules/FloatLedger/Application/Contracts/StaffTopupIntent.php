<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffFloatMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;
use InvalidArgumentException;

/** Staff-keyed Flow 17 intent. Funding request execution has its own identity and is outside this slice. */
final readonly class StaffTopupIntent
{
    public function __construct(
        public FloatAccountKey $account,
        public int $agentId,
        public int $actorId,
        public StaffOperationReference $reference,
        public StaffFloatMovement $movement,
        public ?string $bankReference,
    ) {
        if ($account->tenantId->value !== $reference->tenant->value || $agentId < 1 || $actorId < 1
            || $movement->type !== LedgerEntryType::AdminTopup
            || $movement->evidenceReference !== null || $movement->commissionPeriodReference !== null
            || ($bankReference !== null && trim($bankReference) === '')) {
            throw new InvalidArgumentException('Invalid staff top-up exercise intent.');
        }
    }

    public function sameIntent(self $other): bool
    {
        return $this->account->equals($other->account) && $this->agentId === $other->agentId
            && $this->actorId === $other->actorId && $this->reference->equals($other->reference)
            && $this->movement->signedAmount->equals($other->movement->signedAmount)
            && $this->movement->reason === $other->movement->reason && $this->bankReference === $other->bankReference;
    }
}
