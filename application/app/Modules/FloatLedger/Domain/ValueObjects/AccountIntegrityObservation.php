<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use LogicException;

final readonly class AccountIntegrityObservation
{
    public function __construct(public AccountIntegrityStatus $status, public ?FloatBalance $balance = null)
    {
        if (($status === AccountIntegrityStatus::Verified) !== ($balance !== null)) {
            throw new LogicException('A balance requires a complete verified observation.');
        }
    }
}
