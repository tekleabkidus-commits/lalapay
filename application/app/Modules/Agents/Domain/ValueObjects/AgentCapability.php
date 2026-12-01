<?php

declare(strict_types=1);

namespace App\Modules\Agents\Domain\ValueObjects;

/** Transaction families from domains/02 §3. These are not permission codes. */
enum AgentCapability
{
    case NewDepositRouting;
    case NewWithdrawalAssignment;
    case AwaitingPaymentDeposit;
    case SubmittedDeposit;
    case AssignedWithdrawal;
    case ProcessingWithdrawal;
    case ClaimedWithdrawal;
    case CreateManualDeposit;
    case SubmitTopUpRequest;
    case SubmitCashOutRequest;
    case ExecuteTopUpRequest;
    case ExecuteCashOutRequest;
    case StaffLedgerOperation;
    case SendParentTransfer;
    case ReceiveParentTransfer;
    case CorrectTransfer;
    case PortalLogin;
    case PresenceEligibility;
    case NewExposure;
    case StartedProviderOperation;
}
