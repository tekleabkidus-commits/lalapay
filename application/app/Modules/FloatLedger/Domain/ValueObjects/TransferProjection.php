<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use DomainException;

/** Both sides of Flow 25 before any separately identified recipient recovery. */
final readonly class TransferProjection
{
    private function __construct(
        public AccountFloatSnapshot $sourceAfter,
        public AccountFloatSnapshot $recipientAfter,
    ) {}

    public static function between(AccountFloatSnapshot $source, AccountFloatSnapshot $recipient, Money $amount): self
    {
        if ($source->account->tenantId->value !== $recipient->account->tenantId->value
            || $source->account->accountId === $recipient->account->accountId || !$amount->isPositive()) {
            throw new DomainException('A transfer needs two distinct accounts in the same tenant and a positive amount.');
        }

        return new self($source->projectedBalance($amount->negate()), $recipient->projectedBalance($amount));
    }
}
