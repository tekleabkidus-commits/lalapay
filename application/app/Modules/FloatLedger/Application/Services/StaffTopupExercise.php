<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Services;

use App\Kernel\Financial\FinancialWriteOperation;
use App\Kernel\Secrets\SecretValue;
use App\Kernel\Shared\Money\CurrencyMismatch;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAttemptObservation;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAttemptOrigin;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAuditContext;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupCommitRecord;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupIntent;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupIntentSeal;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupLedgerObservation;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupLedgerReceipt;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupPreviewFacts;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupSealedReadback;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupWriteSet;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitDisposition;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitEvidence;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialEventTime;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialRowLockOrder;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerAppend;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use DomainException;
use InvalidArgumentException;
use JsonException;
use OverflowException;
use SensitiveParameter;

/** Offline Flow 17 composition. It does not open a transaction, take a lock, or persist any effect. */
final readonly class StaffTopupExercise
{
    public const OPERATION = FinancialWriteOperation::StaffKeyedTopup;

    public function __construct(private TenantContext $tenantContext) {}

    /** Report admission must precede these rows; the operation registry is adopted separately. */
    public function rowPlan(StaffTopupIntent $intent): FinancialRowLockOrder
    {
        $tenant = $intent->account->tenantId;
        $this->tenantContext->assertBinding($tenant);

        return new FinancialRowLockOrder($tenant, [], [$intent->account], [$intent->agentId]);
    }

    /**
     * Select a durable readback outcome or prepare the existing bounded offline write-set preview.
     * A no-claim snapshot cannot establish an unsubmitted attempt, rollback, lock or authority.
     */
    public function prepare(
        #[SensitiveParameter] StaffTopupIntent $intent,
        #[SensitiveParameter] StaffTopupAttemptObservation $attempt,
        StaffTopupLedgerObservation $ledger,
        ?StaffTopupPreviewFacts $previewFacts = null,
        #[SensitiveParameter] ?StaffTopupSealedReadback $readback = null,
        ?SecretValue $key = null,
    ): FinancialCommitDisposition|StaffTopupWriteSet {
        $this->tenantContext->assertBinding($intent->account->tenantId);
        $this->tenantContext->assertBinding($intent->reference->tenant);
        $this->tenantContext->assertBinding($attempt->intent->account->tenantId);
        $this->tenantContext->assertBinding($attempt->intent->reference->tenant);
        $this->tenantContext->assertBinding($ledger->reference->tenant);
        if (!$intent->reference->equals($ledger->reference) || !$intent->sameIntent($attempt->intent)) {
            throw new InvalidArgumentException('Preparation requires evidence for the same bound permanent intent.');
        }

        if ($ledger->claimVisible) {
            if ($ledger->receipt === null || $readback === null || $key === null) {
                return FinancialCommitDisposition::ResolveOnPrimary;
            }

            $this->tenantContext->assertBinding($ledger->receipt->entry->account->tenantId);
            $this->tenantContext->assertBinding($readback->recordedIntent->account->tenantId);
            $this->tenantContext->assertBinding($readback->recordedIntent->reference->tenant);

            return $this->resolveSealedLedger(
                $intent, $ledger->receipt, $readback->recordedIntent, $readback->effectLedgerId,
                $readback->effectCorrelation, $readback->auditAndOutboxVerified, $readback->seal,
                $readback->resolvedKeyVersion, $key,
            );
        }

        if ($readback !== null || $attempt->origin === StaffTopupAttemptOrigin::Unresolved) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }
        if ($attempt->origin === StaffTopupAttemptOrigin::ConfirmedOtherRollback) {
            return FinancialCommitDisposition::ReturnRollbackFailure;
        }
        if ($previewFacts === null) {
            throw new InvalidArgumentException('Offline preparation requires the bounded account and event observations.');
        }

        if ($intent->movement->signedAmount->toMinor() !== 1) {
            throw new InvalidArgumentException('The first exercise preview is restricted to a 0.01 ETB credit.');
        }

        $this->tenantContext->assertBinding($previewFacts->account->account->tenantId);

        return $this->compose(
            $intent, $previewFacts->audit, $previewFacts->account, $previewFacts->head, $previewFacts->eventTime,
            $previewFacts->agentId, $previewFacts->agentStatus, $previewFacts->outstandingObligationCount,
        );
    }

    /**
     * Only the active account fixture with a complete empty outstanding-obligation observation is in scope.
     * The future writer supplies the state from one locked attempt after the original security/policy gates.
     */
    public function compose(
        StaffTopupIntent $intent,
        StaffTopupAuditContext $audit,
        AccountFloatSnapshot $before,
        ?LedgerMovement $ledgerHead,
        FinancialEventTime $eventTime,
        int $observedAgentId,
        string $observedAgentStatus,
        ?int $outstandingObligationCount,
    ): StaffTopupWriteSet {
        $tenant = $intent->account->tenantId;
        $this->tenantContext->assertBinding($tenant);
        $this->tenantContext->assertBinding($eventTime->tenant);
        if (!$intent->account->equals($before->account) || $observedAgentId !== $intent->agentId) {
            throw new DomainException('Top-up account projection and agent must match the bound intent.');
        }
        if ($observedAgentStatus !== 'ACTIVE' || $outstandingObligationCount !== 0) {
            throw new DomainException('The bounded top-up exercise requires an active agent and verified empty obligations.');
        }

        $movement = $intent->movement;
        $append = LedgerAppend::next($intent->account, $before->balance, $ledgerHead, $movement->type, $movement->signedAmount);
        $after = $movement->project($before);

        return new StaffTopupWriteSet($intent, $audit, $eventTime, $append, $before, $after);
    }

    /** Never use a computed write set as durable evidence. A missing record alone cannot imply rollback. */
    public function resolveCommit(
        StaffTopupIntent $intent,
        FinancialCommitEvidence $attemptEvidence,
        ?StaffTopupCommitRecord $primaryRecord,
    ): FinancialCommitDisposition {
        $this->tenantContext->assertBinding($intent->account->tenantId);
        if ($attemptEvidence === FinancialCommitEvidence::MatchingDurableOutcome
            || $attemptEvidence === FinancialCommitEvidence::ConflictingDurableOutcome) {
            throw new InvalidArgumentException('Durable commit evidence must come from the primary record.');
        }
        if ($primaryRecord === null) {
            return FinancialCommitDisposition::fromEvidence($attemptEvidence);
        }
        $recorded = $primaryRecord->intent;
        if (!$intent->reference->equals($recorded->reference)) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }
        $entry = $primaryRecord->postedEntry;
        if (!$recorded->account->equals($entry->account) || $entry->type !== LedgerEntryType::AdminTopup
            || !$recorded->movement->signedAmount->equals($entry->amount) || !$primaryRecord->auditAndOutboxVerified) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }

        try {
            $entry->assertFollows($primaryRecord->priorEntry);
        } catch (DomainException|CurrencyMismatch|OverflowException) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }

        return $intent->sameIntent($recorded)
            ? FinancialCommitDisposition::ReturnRecordedOutcome
            : FinancialCommitDisposition::RefuseConflictingIntent;
    }

    /**
     * The audit owner supplies the committed seal and exact historical key version.
     * Missing private or paired effect evidence leaves the original attempt unresolved.
     */
    public function resolveSealedLedger(
        #[SensitiveParameter] StaffTopupIntent $requested,
        StaffTopupLedgerReceipt $ledger,
        #[SensitiveParameter] StaffTopupIntent $recordedIntent,
        int $effectLedgerId,
        string $effectCorrelation,
        bool $auditAndOutboxVerified,
        StaffTopupIntentSeal $seal,
        string $resolvedKeyVersion,
        SecretValue $key,
    ): FinancialCommitDisposition {
        $this->tenantContext->assertBinding($requested->account->tenantId);
        if (!$auditAndOutboxVerified || $effectLedgerId !== $ledger->entryId || $effectCorrelation !== $ledger->correlation) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }
        try {
            if (!$seal->verifies($recordedIntent, $effectLedgerId, $effectCorrelation, $resolvedKeyVersion, $key)) {
                return FinancialCommitDisposition::ResolveOnPrimary;
            }
        } catch (InvalidArgumentException|JsonException) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }

        return $this->resolveObservedLedger($requested, $ledger, $recordedIntent, $effectLedgerId, $effectCorrelation, true);
    }

    /**
     * Join the observed ledger with an independently verified permanent intent and its effects.
     * The private companion owns the bank-reference evidence. A ledger row alone cannot resolve a replay.
     */
    public function resolveObservedLedger(
        StaffTopupIntent $requested,
        StaffTopupLedgerReceipt $ledger,
        StaffTopupIntent $recordedIntent,
        int $effectLedgerId,
        string $effectCorrelation,
        bool $auditAndOutboxVerified,
    ): FinancialCommitDisposition {
        $this->tenantContext->assertBinding($requested->account->tenantId);
        if (!$auditAndOutboxVerified || $effectLedgerId !== $ledger->entryId || $effectCorrelation !== $ledger->correlation
            || !$recordedIntent->reference->equals($ledger->reference) || !$recordedIntent->account->equals($ledger->entry->account)
            || $recordedIntent->agentId !== $ledger->agentId || $recordedIntent->actorId !== $ledger->staffId
            || $recordedIntent->movement->reason !== $ledger->reason || !$recordedIntent->movement->signedAmount->equals($ledger->entry->amount)) {
            return FinancialCommitDisposition::ResolveOnPrimary;
        }
        return $this->resolveCommit($requested, FinancialCommitEvidence::Unknown,
            new StaffTopupCommitRecord($recordedIntent, $ledger->entry, $ledger->previous, true));
    }
}
