<?php

declare(strict_types=1);

namespace App\Kernel\Financial;

/** Source-defined gate families. These enum cases do not assign database lock keys or global ranks. */
enum FinancialOperationGateFamily
{
    case Player;
    case TenantOnBehalf;
    case StaffOnBehalf;
    case FundingProofDigest;
    case AgentHierarchy;
}
