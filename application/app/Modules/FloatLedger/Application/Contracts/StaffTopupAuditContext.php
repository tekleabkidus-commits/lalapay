<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Correlation\CorrelationId;
use InvalidArgumentException;

/** Private audit context for Flow 17. No bank or device details belong in the outbox notification. */
final readonly class StaffTopupAuditContext
{
    public function __construct(public CorrelationId $correlation, public string $ip, public string $device)
    {
        if (filter_var($ip, FILTER_VALIDATE_IP) === false || trim($device) === '') {
            throw new InvalidArgumentException('A top-up audit requires its source IP and device context.');
        }
    }
}
