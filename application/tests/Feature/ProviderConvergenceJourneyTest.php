<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Events\OutboxConsumerReceipt;
use App\Kernel\Events\OutboxDeliveryDisposition as Delivery;
use App\Kernel\Events\OutboxDispatchEvidence as Dispatch;
use App\Kernel\Events\OutboxPublishAssessment as Publish;
use App\Kernel\Events\TimelineObservation;
use App\Kernel\Financial\TenantOutboxReader;
use App\Modules\Audit\Infrastructure\Repositories\RecordedPaymentEventReader;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedDepositTimelineReader;
use App\Modules\FloatLedger\Domain\ValueObjects\ExposureConversion;
use App\Modules\FloatLedger\Domain\ValueObjects\FloatBalance;
use App\Modules\Limits\Domain\ValueObjects\DepositCapAdjustment;
use App\Modules\Tenancy\Domain\Models\HistoricalDayWindow;
use App\Kernel\Shared\Money\Money;
use App\Modules\Deposits\Domain\ValueObjects\RoutedCreditAssessment as Credit;
use App\Modules\Deposits\Infrastructure\Repositories\RoutedCreditReconciliation;
use App\Modules\FloatLedger\Infrastructure\Repositories\RoutedDepositDebitReader;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderReplayDisposition as Replay;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderRequestIdentity;
use App\Modules\Idempotency\Infrastructure\Repositories\TenantProviderReplayReader;
use App\Modules\ProviderIntegrations\Domain\Rules\ProviderFinalityReview;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\AmbiguityReview;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackFinancialContent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackProcessingDisposition as Callback;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as Method;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderEvidenceDisposition;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderFinalityEvidence;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderIdempotency;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderOutcome;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderResult;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantCallbackInboxReader;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderRecoveryScan;
use DateTimeImmutable;
use DateTimeZone;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\FakeFinancialProvider;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

final class ProviderConvergenceJourneyTest extends TestCase
{
    public function test_interrupted_routed_credit_recovery_reconciles_once_and_survives_duplicate_delivery(): void
    {
        $db = new OfflineProviderDatabase();
        $db->installRoutedDepositSchema();
        $now = new DateTimeImmutable('2026-09-02T00:00:00Z');
        $owner = $db->tenant;
        $replay = new TenantProviderReplayReader($db->snapshot);
        $request = new ProviderRequestIdentity($owner, 3, 32, 'SESSION_CREATE', 'session-key', 'request-hash', 'intent-ref');
        self::assertSame(Replay::NeedsClaimAndPermanentGuard, $replay->observe($request, $now)->reviewResourceCreation('checkout_session'));
        $db->store("INSERT INTO public.idempotency_records VALUES (7,'PROVIDER','32',3,32,'SESSION_CREATE','session-key','request-hash',NULL,NULL,'2026-09-03T00:00:00Z','2026-09-01T00:00:00Z')");
        self::assertSame(Replay::AwaitClaimCompletion, $replay->observe($request, $now)->reviewResourceCreation('checkout_session'));
        $db->store("INSERT INTO public.provider_intents VALUES (7,3,'intent-ref','checkout_session',64)");
        // The actor lost the response after durable session creation. Even a new credential resolves to the same binding.
        $rotated = new ProviderRequestIdentity($owner, 3, 33, 'SESSION_CREATE', 'session-key', 'request-hash', 'intent-ref');
        self::assertSame(Replay::RecoverRecordedResource, $replay->observe($rotated, $now)->reviewResourceCreation('checkout_session',64));
        self::assertSame(Replay::ConflictingIntent, $replay->observe($rotated, $now)->reviewResourceCreation('checkout_session',65));
        $db->store("UPDATE public.idempotency_records SET response_status=201,response_body='{}'");
        self::assertSame(Replay::TerminalResponseRecorded, $replay->observe($request, $now)->reviewResourceCreation('checkout_session',64));

        $db->store("INSERT INTO public.deposit_requests VALUES (7,2,3,'DP-1',9,'PROVIDER_CREDIT_PENDING','10.01','ETB',NULL,NULL,64)");
        // The submitted request arrived on the previous statement day. Replay its existing owner calculations.
        $assigned = Money::fromWire(['amount' => '10.00', 'currency' => 'ETB']);
        $credit = Money::fromWire(['amount' => '10.01', 'currency' => 'ETB']);
        $delta = $credit->subtract($assigned);
        $zone = new DateTimeZone('UTC');
        $midnight = new DateTimeImmutable('2026-09-01T00:00:00Z');
        $previousDay = new HistoricalDayWindow($owner, 1, '2026-08-31', $zone, $midnight->modify('-1 day'), $midnight);
        $today = new HistoricalDayWindow($owner, 1, '2026-09-01', $zone, $midnight, $now);
        $adjustment = DepositCapAdjustment::forConfirmation($previousDay, $midnight->modify('-10 minutes'), $assigned,
            $today, $midnight->modify('+10 minutes'), $credit);
        self::assertTrue($adjustment->assignmentAmount->equals($assigned));
        self::assertTrue($adjustment->increaseAmount->equals($delta));
        $zero = $delta->subtract($delta);
        self::assertFalse($adjustment->increaseFits($zero));
        self::assertTrue($adjustment->increaseFits($delta));
        $swap = ExposureConversion::between($assigned, $credit);
        self::assertFalse($swap->fits(new FloatBalance($assigned, $assigned, $zero)));
        self::assertTrue($swap->fits(new FloatBalance($credit, $assigned, $zero)));
        $db->store('ALTER TABLE public.deposit_requests ADD COLUMN expiry_at TEXT');
        $db->store("UPDATE public.deposit_requests SET expiry_at='2026-09-01T00:00:00Z'");
        $db->store('CREATE TABLE public.transaction_state_events (id INTEGER, tenant_id INTEGER, resource_type TEXT, resource_id INTEGER,
            from_status TEXT, to_status TEXT, assignment_version INTEGER, occurred_at TEXT, cause TEXT, actor_id INTEGER)');
        $db->store("INSERT INTO public.transaction_state_events VALUES
            (1,7,'DEPOSIT',2,NULL,'CREATED',NULL,'2026-08-31T23:49:00Z','PLAYER',9),
            (2,7,'DEPOSIT',2,'CREATED','AGENT_ASSIGNED',NULL,'2026-08-31T23:50:00Z','SYSTEM',NULL),
            (3,7,'DEPOSIT',2,'AGENT_ASSIGNED','AWAITING_PAYMENT',NULL,'2026-08-31T23:50:00Z','SYSTEM',NULL),
            (4,7,'DEPOSIT',2,'AWAITING_PAYMENT','PAYMENT_SUBMITTED',NULL,'2026-08-31T23:59:00Z','PLAYER',9),
            (5,7,'DEPOSIT',2,'PAYMENT_SUBMITTED','PROVIDER_CREDIT_PENDING',NULL,'2026-09-01T00:10:00Z','AGENT_ACTION',21)");
        $timeline = new RoutedDepositTimelineReader($db->snapshot, new RecordedPaymentEventReader($db->context));
        self::assertSame(TimelineObservation::Consistent, $timeline->inspect(2, 10));
        $resourceId = $replay->observe($rotated, $now)->boundResourceId;
        self::assertSame($resourceId, $db->pdo->query('SELECT checkout_session_id FROM public.deposit_requests WHERE id=2 AND tenant_id=7 AND integration_id=3')->fetchColumn());
        $db->store('INSERT INTO public.deposit_assignments VALUES (7,2,21)');
        $db->store("INSERT INTO public.agent_float_accounts VALUES (7,4,21,'ETB')");
        $db->store("INSERT INTO public.float_holds VALUES (7,'DEPOSIT',2,4,'10.01','ACTIVE',NULL)");
        $db->store("INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES (8,7,3,'creditPlayer','DP-1','credit-key','pinned-hash','PENDING',NULL,0,NULL)");
        $intent = new FinancialProviderIntent($owner, 3, Method::Credit, 'DP-1', 'credit-key', 'pinned-hash');
        $journal = new TenantProviderJournalReader($db->connection, $db->context);
        $review = new RoutedCreditReconciliation($db->snapshot, $journal, new RoutedDepositDebitReader($db->context));
        self::assertSame(Credit::AwaitingProvider, $review->inspect(2, 8, $intent, 9, $credit));
        $scan = new TenantProviderRecoveryScan($db->snapshot);
        $candidates = fn () => $scan->page($owner, 3, Method::Credit, 0, 10, $now, 60, 10)->candidates;
        [$pending] = $candidates();
        self::assertTrue($journal->stillMatches($pending, $intent));
        $db->store("UPDATE public.provider_operations SET status='IN_FLIGHT',attempt_count=1,last_attempt_at='2026-09-01T23:58:00Z'");
        self::assertFalse($journal->stillMatches($pending, $intent));

        $fake = new FakeFinancialProvider();
        $response = $fake->attempt($intent, ProviderResult::success('ref-3'), loseResponse:true);
        self::assertSame(ProviderOutcome::Ambiguous, $response->outcome);
        [$stale] = $candidates();
        self::assertTrue($journal->stillMatches($stale, $intent));
        $db->store("UPDATE public.provider_operations SET status='AMBIGUOUS' WHERE status='IN_FLIGHT' AND attempt_count=1");
        $db->store("UPDATE public.deposit_requests SET status='RECOVERY_PENDING'");
        $db->store("INSERT INTO public.transaction_state_events VALUES
            (6,7,'DEPOSIT',2,'PROVIDER_CREDIT_PENDING','RECOVERY_PENDING',NULL,'2026-09-01T23:59:00Z','PROVIDER',NULL)");
        self::assertSame(TimelineObservation::Consistent, $timeline->inspect(2, 10));
        self::assertFalse($journal->stillMatches($stale, $intent));
        self::assertSame(Credit::AmbiguousWithActiveHold, $review->inspect(2, 8, $intent, 9, $credit));
        $ambiguous = $journal->observeAttempt(8,$intent);
        self::assertNotNull($ambiguous);
        self::assertSame(AmbiguityReview::ConsiderSameKeyRetry, AmbiguityReview::forAttempt($ambiguous, false, true, ProviderIdempotency::Native, false));
        $retry = $fake->attempt($intent, ProviderResult::definitiveFailure('UNUSED_FIXTURE'));
        self::assertSame(ProviderOutcome::Success, $retry->outcome);
        self::assertSame(1, $fake->executionCount());

        $inbox = new TenantCallbackInboxReader($db->snapshot);
        $content = new CallbackFinancialContent($credit, 'DP-1', 'bound-player');
        $event = "INSERT OR IGNORE INTO public.inbound_provider_callbacks (tenant_id,integration_id,provider_event_ref,event_type,body_digest,signature_valid,received_at,processed_at,processing_result) VALUES (7,3,'evt-3','credit','digest',1,'2026-09-01T23:59:59Z',NULL,NULL)";
        self::assertSame(1, $db->store($event));
        self::assertSame(0, $db->store($event));
        self::assertSame(Callback::Contradiction, $inbox->reviewFinancialContent($intent, $content, 'evt-3','credit','digest',
            new CallbackFinancialContent($credit, 'DP-1', 'foreign-player')));
        self::assertSame(Callback::AwaitOwnerFinalityReview, $inbox->reviewFinancialContent($intent, $content, 'evt-3','credit','digest',$content));
        self::assertSame(ProviderEvidenceDisposition::ConflictingFinality, ProviderFinalityReview::assess($intent, [
            new ProviderFinalityEvidence($intent, $retry), new ProviderFinalityEvidence($intent, ProviderResult::definitiveFailure('CONTRADICTORY_FIXTURE')),
        ]));
        // The contradictory branch ends with an active hold. Only the independently resolved success branch below has a posting.
        self::assertSame(Credit::AmbiguousWithActiveHold, $review->inspect(2, 8, $intent, 9, $credit));

        $db->pdo->exec("PRAGMA query_only=OFF; BEGIN; UPDATE public.provider_operations SET status='SUCCESS',provider_ref='ref-3'; ROLLBACK; PRAGMA query_only=ON");
        self::assertSame(Credit::AmbiguousWithActiveHold, $review->inspect(2, 8, $intent, 9, $credit));
        // Inject consistent post-commit facts from their respective owners in one isolated fixture transaction.
        $db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            BEGIN;
            UPDATE public.provider_operations SET status='SUCCESS',provider_ref='ref-3';
            INSERT INTO public.transaction_state_events VALUES
                (7,7,'DEPOSIT',2,'RECOVERY_PENDING','CONFIRMED',NULL,'2026-09-02T00:00:00Z','PROVIDER',NULL);
            UPDATE public.deposit_requests SET status='CONFIRMED',finalized_at='2026-09-02T00:00:00Z',provider_finality_ref='ref-3';
            INSERT INTO public.agent_float_ledger_entries VALUES (7,88,4,8,'DP-1','DEPOSIT_DEBIT','-10.01','ETB',NULL,NULL,'2026-09-02T00:00:00Z');
            UPDATE public.float_holds SET status='CONVERTED',converted_ledger_entry_id=88;
            UPDATE public.inbound_provider_callbacks SET processed_at='2026-09-02T00:00:00Z',processing_result='PROCESSED';
            INSERT INTO public.outbox_messages (tenant_id,event_id,event_type,resource_type,resource_id,resource_version,schema_version,status,attempt_count,created_at,available_at,published_at) VALUES (7,'70000000-0000-4000-8000-000000000003','deposit.confirmed','deposit',2,3,1,
                'PENDING',0,'2026-09-02T00:00:00Z','2026-09-02T00:00:00Z',NULL);
            COMMIT;
            PRAGMA query_only=ON;
            SQL);
        self::assertSame(TimelineObservation::Consistent, $timeline->inspect(2, 10));
        self::assertSame(Credit::MatchedPostedEffect, $review->inspect(2, 8, $intent, 9, $credit));
        self::assertSame([], $candidates());
        self::assertSame(Callback::PreviouslyProcessed, $inbox->reviewFinancialContent($intent,$content,'evt-3','credit','digest',$content));

        $outbox = new TenantOutboxReader($db->snapshot);
        $id = '70000000-0000-4000-8000-000000000003';
        $pendingEvent = $outbox->observe($owner, $id);
        self::assertNotNull($pendingEvent);
        self::assertSame(Publish::DeliveryUncertain, $pendingEvent->reviewDispatch($pendingEvent,$now,Dispatch::OutcomeUnknown,2));
        $consumed = new OutboxConsumerReceipt('reports',$pendingEvent);
        self::assertSame(Delivery::PreviouslyApplied,$pendingEvent->reviewDelivery('reports',$consumed,null));
        self::assertSame(Publish::PublicationRecordExpected, $pendingEvent->reviewDispatch($pendingEvent,$now,Dispatch::AllDispatched,2));
        $db->store("UPDATE public.outbox_messages SET status='PUBLISHED',published_at='2026-09-02T00:00:00Z'");
        $published = $outbox->observe($owner,$id);
        self::assertNotNull($published);
        self::assertSame(Publish::StaleObservation, $pendingEvent->reviewDispatch($published,$now,Dispatch::AllDispatched,2));
        self::assertSame(Publish::NotDue, $published->reviewDispatch($published,$now,Dispatch::AllDispatched,2));
        self::assertSame(Delivery::PreviouslyApplied, $published->reviewDelivery('reports',$consumed,null));
        self::assertSame(Delivery::RequiresConsumerGuards, $published->reviewDelivery('notifications',null,null));
        self::assertSame(1, $fake->executionCount());
        self::assertSame('1', (string) $db->pdo->query('SELECT count(*) FROM public.agent_float_ledger_entries')->fetchColumn());
    }
}
