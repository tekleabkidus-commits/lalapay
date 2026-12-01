<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Amount is the routed request or manual deposit amount. confirmedAmount is available at finality. */
final readonly class ReservationSource
{
    public int $agentId;
    public string $reference;
    public string $status;

    public function __construct(
        public TenantId $tenant,
        public string $type,
        public int $id,
        mixed $agentId,
        mixed $reference,
        mixed $status,
        public Money $amount,
        public ?Money $confirmedAmount,
    ) {
        // PDO can return a bigint as an integer or its canonical decimal string.
        if (is_string($agentId) && (string) (int) $agentId === $agentId) {
            $agentId = (int) $agentId;
        }
        if (!is_int($agentId) || $agentId < 1 || !is_string($reference) || trim($reference) === ''
            || !is_string($status) || $status === '') {
            throw new InvalidArgumentException('Invalid stored reservation source identity or state.');
        }
        $this->agentId = $agentId;
        $this->reference = $reference;
        $this->status = $status;
    }
}
