<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DateTimeImmutable;
use DomainException;

/** One OUTSTANDING row from the complete account-scoped input to Flow 23. */
final readonly class OutstandingObligation
{
    public function __construct(
        public FloatAccountKey $account,
        public int $id,
        public int $originalEntryId,
        public DateTimeImmutable $createdAt,
        public Money $amount,
    ) {
        if (min($id, $originalEntryId) < 1 || !$amount->currency()->isEnabled() || !$amount->isPositive()) {
            throw new DomainException('Invalid outstanding obligation identity or full amount.');
        }
    }
}
