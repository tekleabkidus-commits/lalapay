<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Domain\ValueObjects;

use App\Kernel\Shared\Money\Money;
use InvalidArgumentException;

/** Immutable submission tuple from domains/29 §3. Canonical money and an explicit JSON null distinguish absent proof. */
final readonly class FundingPayload
{
    public string $hash;

    public function __construct(public string $kind, public Money $amount, ?string $bankReference, ?string $proofDigest)
    {
        if (!in_array($kind, ['TOPUP', 'CASHOUT'], true) || !$amount->isPositive()
            || ($proofDigest !== null && preg_match('/\A[0-9a-f]{64}\z/', $proofDigest) !== 1)) {
            throw new InvalidArgumentException('Invalid funding submission payload.');
        }
        $bytes = json_encode([$kind, $amount->toString(), $amount->currency()->value, $bankReference, $proofDigest],
            JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_LINE_TERMINATORS);
        $this->hash = hash('sha256', $bytes);
    }
}
