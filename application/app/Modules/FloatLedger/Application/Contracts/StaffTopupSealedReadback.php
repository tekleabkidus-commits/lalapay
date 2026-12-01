<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use SensitiveParameter;

/** Independently corroborated paired effects and normalized recorded private intent. */
final readonly class StaffTopupSealedReadback
{
    public function __construct(
        #[SensitiveParameter] public StaffTopupIntent $recordedIntent,
        public int $effectLedgerId,
        public string $effectCorrelation,
        public bool $auditAndOutboxVerified,
        public StaffTopupIntentSeal $seal,
        public string $resolvedKeyVersion,
    ) {}
}
