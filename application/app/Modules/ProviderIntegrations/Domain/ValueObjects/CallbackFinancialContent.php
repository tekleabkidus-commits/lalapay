<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use InvalidArgumentException;

/** Normalized contents of the bound financial intent or authenticated callback, api/07 INV-020. */
final readonly class CallbackFinancialContent
{
    public function __construct(public Money $amount, private string $transactionReference, private string $playerBinding)
    {
        if (trim($transactionReference) === '' || trim($playerBinding) === '') {
            throw new InvalidArgumentException('Incomplete callback financial content.');
        }
    }

    public function matches(self $other): bool
    {
        return $this->amount->equals($other->amount) && $this->transactionReference === $other->transactionReference
            && hash_equals($this->playerBinding, $other->playerBinding);
    }

    public function belongsTo(FinancialProviderIntent $intent): bool
    {
        return $intent->hasTransactionReference($this->transactionReference);
    }
}
