<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use SensitiveParameter;

/** Independently observed attempt status for the original exact intent, never admission authority. */
final readonly class StaffTopupAttemptObservation
{
    public function __construct(
        #[SensitiveParameter] public StaffTopupIntent $intent,
        public StaffTopupAttemptOrigin $origin,
    ) {}
}
