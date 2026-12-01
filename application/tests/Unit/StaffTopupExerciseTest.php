<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Financial\FinancialOperationGateFamily;
use App\Kernel\Financial\FinancialWriteOperation;
use App\Kernel\Secrets\SecretValue;
use App\Kernel\Shared\Money\Currency;
use App\Kernel\Shared\Money\Money;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupAuditContext;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupCommitRecord;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupIntent;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupIntentSeal;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupLedgerReceipt;
use App\Modules\FloatLedger\Application\Contracts\StaffTopupWriteSet;
use App\Modules\FloatLedger\Application\Services\StaffTopupExercise;
use App\Modules\FloatLedger\Domain\ValueObjects\AccountFloatSnapshot;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitDisposition;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialCommitEvidence;
use App\Modules\FloatLedger\Domain\ValueObjects\FinancialEventTime;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatAccountKey;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerEntryType;
use App\Modules\FloatLedger\Domain\ValueObjects\LedgerMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffFloatMovement;
use App\Modules\FloatLedger\Domain\ValueObjects\StaffOperationReference;
use DateTimeImmutable;
use DomainException;
use InvalidArgumentException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class StaffTopupExerciseTest extends TestCase
{
    private static function money(int $minor): Money
    {
        return Money::ofMinor($minor, Currency::ETB);
    }

    private static function intent(TenantId $tenant, int $actor = 31, int $amount = 3701, string $reason = 'Synthetic reconciliation'): StaffTopupIntent
    {
        return new StaffTopupIntent(
            new FloatAccountKey($tenant, 41), 53, $actor,
            new StaffOperationReference($tenant, '3c4f5555-6ab8-40d4-b02f-e61ecdd95b00'),
            new StaffFloatMovement(LedgerEntryType::AdminTopup, self::money($amount), $reason),
            'synthetic-bank-ref',
        );
    }

    private static function audit(): StaffTopupAuditContext
    {
        return new StaffTopupAuditContext(CorrelationId::mint(), '192.0.2.12', 'synthetic-device');
    }

    public function test_one_tenant_bound_topup_combines_the_next_append_projection_and_audit_context(): void
    {
        $context = new TenantContext;
        $tenant = $context->bind(9);
        $intent = self::intent($tenant);
        $exercise = new StaffTopupExercise($context);
        $lockPlan = $exercise->rowPlan($intent);
        self::assertSame([], $lockPlan->transactionIds);
        self::assertSame([$intent->account], $lockPlan->accounts);
        self::assertSame([53], $lockPlan->agentIds);

        $before = new AccountFloatSnapshot($intent->account, new FloatBalance(self::money(10000), self::money(3100), self::money(1000)));
        $previous = new LedgerMovement($intent->account, 12, LedgerEntryType::AdminTopup, self::money(9000), self::money(10000));
        $clock = new DateTimeImmutable('2026-12-01T00:00:00.100000Z');
        $floor = new DateTimeImmutable('2026-12-01T00:00:00.100001Z');
        $eventTime = FinancialEventTime::fromDatabaseObservations($tenant, $clock, $tenant, $floor);
        $audit = self::audit();

        $plan = $exercise->compose($intent, $audit, $before, $previous, $eventTime, 53, 'ACTIVE', 0);
        self::assertSame($intent, $plan->intent);
        self::assertSame($audit, $plan->audit);
        self::assertSame('00:00:00.100001', $plan->eventTime->instant->format('H:i:s.u'));
        self::assertSame(13, $plan->append->sequence);
        self::assertSame(13701, $plan->append->balanceAfter->toMinor());
        self::assertTrue($plan->append->balanceAfter->equals($plan->after->balance->ledgerBalance));
        self::assertSame(10000, $plan->before->balance->ledgerBalance->toMinor());
        self::assertSame(9601, $plan->after->balance->available->toMinor());
        self::assertSame(3100, $plan->after->balance->activeExposure->toMinor());
        self::assertSame(1000, $plan->after->balance->activeHolds->toMinor());
        self::assertSame('agents.topup_balance', StaffTopupWriteSet::PERMISSION);
        self::assertSame('agent.float_changed', StaffTopupWriteSet::OUTBOX_EVENT);
    }

    public function test_private_seal_binds_the_exact_optional_reference_and_committed_row(): void
    {
        $context = new TenantContext;
        $tenant = $context->bind(9);
        $stored = self::intent($tenant);
        $exercise = new StaffTopupExercise($context);
        $amount = self::money(3701);
        $entry = new LedgerMovement($stored->account, 1, LedgerEntryType::AdminTopup, $amount, $amount);
        $ledger = new StaffTopupLedgerReceipt($stored->reference, 71, 53, 31, $stored->movement->reason,
            'synthetic-correlation', new DateTimeImmutable('2026-12-01T00:00:00Z'), $entry, null);
        $key = new SecretValue(str_repeat('a', 32));
        $seal = StaffTopupIntentSeal::issue($stored, 71, $ledger->correlation, 'fixture-v1', $key);
        $noBank = new StaffTopupIntent($stored->account, 53, 31, $stored->reference, $stored->movement, null);
        $otherBank = new StaffTopupIntent($stored->account, 53, 31, $stored->reference, $stored->movement, 'Synthetic-bank-ref');

        self::assertSame(FinancialCommitDisposition::ReturnRecordedOutcome,
            $exercise->resolveSealedLedger($stored, $ledger, $stored, 71, $ledger->correlation, true, $seal, 'fixture-v1', $key));
        self::assertSame(FinancialCommitDisposition::RefuseConflictingIntent,
            $exercise->resolveSealedLedger($noBank, $ledger, $stored, 71, $ledger->correlation, true, $seal, 'fixture-v1', $key));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveSealedLedger($stored, $ledger, $noBank, 71, $ledger->correlation, true, $seal, 'fixture-v1', $key));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveSealedLedger($stored, $ledger, $stored, 72, $ledger->correlation, true, $seal, 'fixture-v1', $key));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveSealedLedger($stored, $ledger, $stored, 71, $ledger->correlation, false, $seal, 'fixture-v1', $key));
        self::assertFalse($seal->verifies($stored, 71, $ledger->correlation, 'fixture-v2', $key));
        self::assertFalse($seal->verifies($stored, 71, 'other-correlation', 'fixture-v1', $key));
        self::assertFalse($seal->verifies($otherBank, 71, $ledger->correlation, 'fixture-v1', $key));
        self::assertFalse($seal->verifies($stored, 71, $ledger->correlation, 'fixture-v1', new SecretValue(str_repeat('b', 32))));
        self::assertTrue(StaffTopupIntentSeal::issue($noBank, 71, $ledger->correlation, 'fixture-v1', $key)
            ->verifies($noBank, 71, $ledger->correlation, 'fixture-v1', $key));
    }

    public function test_operation_family_mapping_preserves_source_equivalence_and_tenant_before_actor(): void
    {
        self::assertSame([], StaffTopupExercise::OPERATION->operationGateFamilies());
        foreach ([FinancialWriteOperation::PlayerDepositCreation, FinancialWriteOperation::PlayerWithdrawalCreation,
            FinancialWriteOperation::PlayerWithdrawalCancel] as $operation) {
            self::assertSame([FinancialOperationGateFamily::Player], $operation->operationGateFamilies());
        }
        self::assertSame([FinancialOperationGateFamily::TenantOnBehalf, FinancialOperationGateFamily::StaffOnBehalf],
            FinancialWriteOperation::StaffOnBehalfDepositConfirmation->operationGateFamilies());
        self::assertSame([FinancialOperationGateFamily::FundingProofDigest], FinancialWriteOperation::FundingProofSubmission->operationGateFamilies());
        self::assertSame(FinancialWriteOperation::FundingProofSubmission->operationGateFamilies(),
            FinancialWriteOperation::FundingProofBlocklisting->operationGateFamilies());
        self::assertSame([FinancialOperationGateFamily::AgentHierarchy], FinancialWriteOperation::AgentReparent->operationGateFamilies());
        self::assertSame(FinancialWriteOperation::AgentReparent->operationGateFamilies(),
            FinancialWriteOperation::ParentSubAgentTransfer->operationGateFamilies());
        self::assertSame(FinancialWriteOperation::AgentReparent->operationGateFamilies(),
            FinancialWriteOperation::StaffFullTransferCorrection->operationGateFamilies());
    }

    public static function outOfScopeFixtures(): iterable
    {
        yield 'unknown obligations' => [53, 'ACTIVE', null];
        yield 'nonempty obligations' => [53, 'ACTIVE', 1];
        yield 'risk-frozen needs recovery path' => [53, 'RISK_FROZEN', 0];
        yield 'another agent' => [52, 'ACTIVE', 0];
    }

    #[DataProvider('outOfScopeFixtures')]
    public function test_exercise_rejects_an_unverified_or_out_of_scope_account(int $agent, string $status, ?int $count): void
    {
        $context = new TenantContext;
        $tenant = $context->bind(9);
        $intent = self::intent($tenant);
        $before = new AccountFloatSnapshot($intent->account, new FloatBalance(self::money(0), self::money(0), self::money(0)));
        $at = new DateTimeImmutable('2026-12-01T00:00:00Z');
        $time = FinancialEventTime::fromDatabaseObservations($tenant, $at, $tenant, $at);

        $this->expectException(DomainException::class);
        (new StaffTopupExercise($context))->compose($intent, self::audit(), $before, null, $time, $agent, $status, $count);
    }

    public function test_retry_requires_primary_commit_evidence_or_definitive_rollback(): void
    {
        $context = new TenantContext;
        $tenant = $context->bind(9);
        $intent = self::intent($tenant);
        $exercise = new StaffTopupExercise($context);
        $entry = new LedgerMovement($intent->account, 1, LedgerEntryType::AdminTopup, self::money(3701), self::money(3701));
        $unknown = FinancialCommitEvidence::Unknown;

        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary, $exercise->resolveCommit($intent, $unknown, null));
        self::assertSame(FinancialCommitDisposition::RetryFromAdmission,
            $exercise->resolveCommit($intent, FinancialCommitEvidence::RetryableDatabaseRollback, null));
        self::assertSame(FinancialCommitDisposition::ReturnRecordedOutcome,
            $exercise->resolveCommit($intent, $unknown, new StaffTopupCommitRecord($intent, $entry, null, true)));
        self::assertSame(FinancialCommitDisposition::RefuseConflictingIntent,
            $exercise->resolveCommit($intent, $unknown, new StaffTopupCommitRecord(self::intent($tenant, 32), $entry, null, true)));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveCommit($intent, $unknown, new StaffTopupCommitRecord(self::intent(TenantId::fromInt(10)), $entry, null, true)));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveCommit($intent, $unknown, new StaffTopupCommitRecord($intent, $entry, null, false)));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveCommit($intent, $unknown, new StaffTopupCommitRecord(self::intent($tenant, 32), $entry, null, false)));
        $drift = new LedgerMovement($intent->account, 1, LedgerEntryType::AdminTopup, self::money(3701), self::money(3800));
        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            $exercise->resolveCommit($intent, $unknown, new StaffTopupCommitRecord($intent, $drift, null, true)));
    }

    public function test_an_overflowing_committed_history_requires_primary_reconciliation(): void
    {
        $context = new TenantContext;
        $tenant = $context->bind(9);
        $intent = self::intent($tenant);
        $maximum = Money::of('9999999999999999.99', Currency::ETB);
        $previous = new LedgerMovement($intent->account, 1, LedgerEntryType::AdminTopup, $maximum, $maximum);
        $entry = new LedgerMovement($intent->account, 2, LedgerEntryType::AdminTopup, self::money(3701), $maximum);
        $record = new StaffTopupCommitRecord($intent, $entry, $previous, true);

        self::assertSame(FinancialCommitDisposition::ResolveOnPrimary,
            (new StaffTopupExercise($context))->resolveCommit($intent, FinancialCommitEvidence::Unknown, $record));
    }

    public function test_durable_commit_claim_without_primary_record_is_rejected(): void
    {
        $context = new TenantContext;
        $tenant = $context->bind(9);
        $this->expectException(InvalidArgumentException::class);

        (new StaffTopupExercise($context))->resolveCommit(self::intent($tenant), FinancialCommitEvidence::MatchingDurableOutcome, null);
    }
}
