<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Shared\Money\Money;
use App\Modules\ProviderIntegrations\Domain\Rules\ProviderFinalityReview;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\AmbiguityReview;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackAckSemantics as Ack;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackAcknowledgementEvidence as Receipt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackFinancialContent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackInboxState as Inbox;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\JournalAttempt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderEvidenceDisposition as Evidence;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderFinalityEvidence;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderIdempotency as Policy;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus as Status;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderOutcome;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderResult;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\StatusLookupVisibility;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantCallbackInboxReader;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use DateTimeImmutable;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\FakeFinancialProvider;
use Tests\Fixtures\Provider\OfflineProviderDatabase;
use UnexpectedValueException;

final class OfflineProviderRecoveryTest extends TestCase
{
    private OfflineProviderDatabase $db;
    private TenantCallbackInboxReader $inbox;

    protected function setUp(): void
    {
        $this->db = new OfflineProviderDatabase();
        $this->inbox = new TenantCallbackInboxReader($this->db->snapshot);
    }

    public function test_response_loss_stale_attempt_same_intent_replay_and_conflicting_callback_in_one_harness(): void
    {
        $owner = $this->db->tenant;
        $journal = new TenantProviderJournalReader($this->db->connection, $this->db->context);
        $intent = new FinancialProviderIntent($owner, 3, FinancialAdapterMethod::Credit, 'DP-1', 'key', 'hash');
        $this->db->store("INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES (8,7,3,'creditPlayer','DP-1','key','hash','PENDING',NULL,0,NULL)");
        self::assertSame(Status::Pending, $journal->observeAttempt(8, $intent)?->status);

        $this->db->store("UPDATE public.provider_operations SET status='IN_FLIGHT',attempt_count=1,last_attempt_at='2026-09-01 12:00:00.123456+00'");
        $fake = new FakeFinancialProvider();
        $result = $fake->attempt($intent, ProviderResult::success('synthetic-ref'), loseResponse: true);
        self::assertSame(ProviderOutcome::Ambiguous, $result->outcome);
        $inFlight = $journal->observeAttempt(8, $intent);
        self::assertNotNull($inFlight);
        self::assertFalse($inFlight->isStaleInFlight(new DateTimeImmutable('2026-09-01T12:01:15.123456Z'), 60, 15));
        self::assertTrue($inFlight->isStaleInFlight(new DateTimeImmutable('2026-09-01T15:01:15.123457+03:00'), 60, 15));
        self::assertNull($journal->observeAttempt(8, new FinancialProviderIntent($owner, 3, FinancialAdapterMethod::Credit, 'DP-1', 'different', 'hash')));

        // Inject the recovery worker's committed CAS result into the fixture.
        $cas = "UPDATE public.provider_operations SET status='AMBIGUOUS' WHERE id=8 AND tenant_id=7 AND integration_id=3 AND status='IN_FLIGHT' AND attempt_count=1";
        self::assertSame(1, $this->db->store($cas));
        self::assertSame(0, $this->db->store($cas));
        $ambiguous = $journal->observeAttempt(8, $intent);
        self::assertNotNull($ambiguous);
        self::assertSame(AmbiguityReview::LookupOriginal, AmbiguityReview::forAttempt($ambiguous, true, true, Policy::Native, false));
        $lookup = ProviderResult::fromNotFound(true, StatusLookupVisibility::CompletedOnly);
        self::assertSame(AmbiguityReview::ConsiderSameKeyRetry, AmbiguityReview::forAttempt($ambiguous, false, true, Policy::Native, false));
        $replayed = $fake->attempt($intent, ProviderResult::definitiveFailure('SECOND_SCRIPT'));
        self::assertSame(1, $fake->executionCount());

        $this->db->store("INSERT INTO public.inbound_provider_callbacks (tenant_id,integration_id,provider_event_ref,event_type,body_digest,signature_valid,received_at,processed_at,processing_result) VALUES (7,3,'event','credit','digest',1,'2026-09-01T12:02:00Z',NULL,NULL)");
        self::assertSame(Inbox::AwaitingProcessing, $this->inbox->observe($owner, 3, 'event', 'credit', 'digest'));
        self::assertSame(Inbox::ContentConflict, $this->inbox->observe($owner, 3, 'event', 'credit', 'other-digest'));
        $expected = new CallbackFinancialContent(Money::fromWire(['amount'=>'1.00','currency'=>'ETB']), 'DP-1', 'player');
        self::assertTrue($expected->belongsTo($intent));
        self::assertTrue($expected->matches(new CallbackFinancialContent(Money::fromWire(['amount'=>'1.00','currency'=>'ETB']), 'DP-1', 'player')));

        $signals = [new ProviderFinalityEvidence($intent, $replayed), new ProviderFinalityEvidence($intent, $lookup)];
        self::assertSame(Evidence::SuccessEvidence, ProviderFinalityReview::assess($intent, $signals));
        $signals[] = new ProviderFinalityEvidence($intent, ProviderResult::definitiveFailure('VERIFIED_DECLINE'));
        self::assertSame(Evidence::ConflictingFinality, ProviderFinalityReview::assess($intent, $signals));
        self::assertSame(Status::Ambiguous, $journal->observe(8, $intent));
    }

    public function test_recovery_respects_budget_visibility_and_certified_same_key_window(): void
    {
        $at = new DateTimeImmutable('2026-09-01T00:00:00Z');
        $attempt = new JournalAttempt(Status::Ambiguous, 2, $at);
        foreach ([Policy::None, null, Policy::Emulated] as $policy) {
            self::assertSame(AmbiguityReview::EscalateForVerification, AmbiguityReview::forAttempt($attempt, false, true, $policy, false));
        }
        self::assertSame(AmbiguityReview::ConsiderSameKeyRetry, AmbiguityReview::forAttempt($attempt, false, true, Policy::Emulated, true));
        self::assertSame(AmbiguityReview::EscalateForVerification, AmbiguityReview::forAttempt($attempt, true, false, Policy::Native, false));
        self::assertFalse($attempt->isStaleInFlight($at->modify('+1 year'), 1, 0));
        $this->expectException(InvalidArgumentException::class);
        new JournalAttempt(Status::InFlight, 0, null);
    }

    public function test_unattempted_financial_journal_rows_cannot_supply_post_attempt_evidence(): void
    {
        foreach ([Status::InFlight, Status::Ambiguous, Status::Success, Status::Failed] as $status) {
            try {
                new JournalAttempt($status, 0, null);
                self::fail('Unattempted financial operation accepted as '.$status->value);
            } catch (InvalidArgumentException) {
                self::assertTrue(true);
            }
        }
    }

    public function test_inbox_replays_are_scoped_and_content_conflicts_never_supply_finality(): void
    {
        $owner = $this->db->tenant;
        $insert = "INSERT OR IGNORE INTO public.inbound_provider_callbacks (tenant_id,integration_id,provider_event_ref,event_type,body_digest,signature_valid,received_at,processed_at,processing_result) VALUES (7,3,'event','credit','digest',1,'2026-09-01T12:02:00Z',NULL,NULL)";
        self::assertSame(1, $this->db->store($insert));
        self::assertSame(0, $this->db->store($insert));
        self::assertSame(Inbox::NoMatchingRow, $this->inbox->observe($owner, 4, 'event', 'credit', 'digest'));
        self::assertSame(Inbox::ContentConflict, $this->inbox->observe($owner, 3, 'event', 'refund', 'digest'));
        $this->db->store("UPDATE public.inbound_provider_callbacks SET signature_valid=0");
        self::assertSame(Inbox::InvalidSignatureRecorded, $this->inbox->observe($owner, 3, 'event', 'credit', 'digest'));
        $this->db->store("UPDATE public.inbound_provider_callbacks SET signature_valid=1,processed_at='2026-09-01T12:03:00Z', processing_result='MISMATCH'");
        self::assertSame(Inbox::ContentConflict, $this->inbox->observe($owner, 3, 'event', 'credit', 'digest'));
        foreach (['SUPERSEDED' => Inbox::Superseded, 'NO_OP' => Inbox::Superseded, 'PROCESSED' => Inbox::ProcessingRecorded] as $result => $state) {
            $this->db->store('UPDATE public.inbound_provider_callbacks SET processing_result=?', [$result]);
            self::assertSame($state, $this->inbox->observe($owner, 3, 'event', 'credit', 'digest'));
        }
        $this->db->context->clear();
        $other = $this->db->context->bind(8);
        self::assertSame(Inbox::NoMatchingRow, $this->inbox->observe($other, 3, 'event', 'credit', 'digest'));
        $this->expectException(InvalidArgumentException::class);
        $this->inbox->observe($owner, 3, 'event', 'credit', 'digest');
    }

    public function test_inbox_commit_and_processing_markers_have_only_the_declared_acknowledgement_meaning(): void
    {
        foreach (Inbox::cases() as $state) {
            $hasReceipt = in_array($state, [Inbox::AwaitingProcessing, Inbox::ProcessingRecorded, Inbox::Superseded], true);
            self::assertSame($hasReceipt ? Receipt::ReceivedOnly : Receipt::NoMatchedReceipt, Receipt::assess($state, Ack::ReceivedOnly));
            self::assertSame($hasReceipt ? Receipt::NeedsAdapterFinalityContract : Receipt::NoMatchedReceipt, Receipt::assess($state, Ack::FinancialFinality));
            self::assertSame(Receipt::NoMatchedReceipt, Receipt::assess($state, null));
        }
    }

    public function test_intent_contents_match_exact_amount_currency_reference_and_player(): void
    {
        $amount = Money::fromWire(['amount'=>'0.01','currency'=>'ETB']);
        $expected = new CallbackFinancialContent($amount, 'DP-1', 'player');
        foreach ([new CallbackFinancialContent($amount,'DP-2','player'), new CallbackFinancialContent($amount,'DP-1','Player'),
            new CallbackFinancialContent(Money::fromWire(['amount'=>'1.01','currency'=>'ETB']), 'DP-1','player')] as $other) {
            self::assertFalse($expected->matches($other));
        }
        self::assertFalse($expected->belongsTo(new FinancialProviderIntent($this->db->tenant, 3, FinancialAdapterMethod::Credit, 'DP-2', 'key', 'hash')));
    }

    public function test_malformed_processing_time_cannot_supply_a_processed_marker(): void
    {
        $this->db->store("INSERT INTO public.inbound_provider_callbacks (tenant_id,integration_id,provider_event_ref,event_type,body_digest,signature_valid,received_at,processed_at,processing_result) VALUES (7,3,'event','credit','digest',1,'2026-09-01T12:02:00Z','yesterday','OK')");
        $this->expectException(UnexpectedValueException::class);
        $this->inbox->observe($this->db->tenant, 3, 'event', 'credit', 'digest');
    }
}
