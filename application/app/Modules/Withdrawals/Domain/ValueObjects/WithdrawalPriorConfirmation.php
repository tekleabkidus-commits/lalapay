<?php

declare(strict_types=1);

namespace App\Modules\Withdrawals\Domain\ValueObjects;

use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use InvalidArgumentException;

/** Expected immutable journal identity for an exception credit's linked failed confirmation. */
final readonly class WithdrawalPriorConfirmation
{
    public function __construct(public int $journalId, public JournalIntent $intent)
    {
        if ($journalId < 1 || !$intent->isWithdrawalConfirmation()) {
            throw new InvalidArgumentException('Expected an earlier withdrawal confirmation identity.');
        }
    }
}
