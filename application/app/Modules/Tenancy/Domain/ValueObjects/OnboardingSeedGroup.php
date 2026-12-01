<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Domain\ValueObjects;

/** Internal evidence groups from domains/01 §3. */
enum OnboardingSeedGroup
{
    case ProtectedWithdrawalReasons;
    case DefaultReasonTemplates;
    case SettingsDefaults;
    case MethodAdoption;
    case GrantBoundary;
    case BrandingDefaults;
    case ReportCheckpoint;
}
