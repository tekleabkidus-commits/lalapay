<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Events\OutboxDispatchEvidence as Dispatch;
use App\Kernel\Events\OutboxPublishAssessment as Publish;
use App\Kernel\Financial\TenantOutboxReader;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderClaimState as Claim;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderReplayDisposition as Replay;
use App\Modules\Idempotency\Domain\ValueObjects\ProviderReplayObservation;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as Method;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderRecoveryScan;
use DateTimeImmutable;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\OfflineProviderDatabase;

final class ProviderRecoverySchedulingTest extends TestCase
{
    public function test_scan_is_bounded_scoped_and_resumes_after_examined_rows_including_fresh_flights(): void
    {
        $db = new OfflineProviderDatabase();
        $scan = new TenantProviderRecoveryScan($db->snapshot);
        $at = new DateTimeImmutable('2026-09-02T00:00:00.000001Z');
        $db->pdo->exec(<<<'SQL'
            PRAGMA query_only=OFF;
            INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES
            (1,7,3,'creditPlayer','DP-1','key1','hash','IN_FLIGHT',NULL,1,'2026-09-01T23:59:00.000001Z'),
            (2,7,3,'creditPlayer','DP-2','key2','hash','IN_FLIGHT',NULL,1,'2026-09-01T23:59:00.000000Z'),
            (3,7,3,'creditPlayer','DP-3','key3','hash','AMBIGUOUS',NULL,2,'2026-09-02T00:00:00.000002Z'),
            (4,7,3,'creditPlayer','DP-4','key4','hash','AMBIGUOUS',NULL,2,'2026-09-01T23:58:00Z'),
            (5,7,3,'creditPlayer','DP-5','key5','hash','PENDING',NULL,0,NULL),
            (6,7,3,'holdWithdrawal','WD-6','key6','hash','PENDING',NULL,0,NULL),
            (7,8,3,'creditPlayer','DP-7','key7','hash','PENDING',NULL,0,NULL),
            (8,7,4,'creditPlayer','DP-8','key8','hash','PENDING',NULL,0,NULL),
            (9,7,3,'creditPlayer','DP-9','key9','hash','SUCCESS','ref',1,'2026-09-01T22:00:00Z');
            PRAGMA query_only=ON;
            SQL);
        $page = fn (int $after) => $scan->page($db->tenant,3,Method::Credit,$after,1,$at,59,1);
        $p1 = $page(0);
        self::assertSame([], $p1->candidates);
        self::assertSame(1, $p1->continueAfterJournalId);
        $p2 = $page(1);
        self::assertSame([2], array_column($p2->candidates, 'journalId'));
        self::assertSame(2, $p2->continueAfterJournalId);
        self::assertSame([], $page(2)->candidates);
        $p4 = $page(3);
        self::assertSame([4], array_column($p4->candidates, 'journalId'));
        $p5 = $page(4);
        self::assertSame([5], array_column($p5->candidates, 'journalId'));
        self::assertNull($p5->continueAfterJournalId);

        $journal = new TenantProviderJournalReader($db->connection, $db->context);
        $expected = new FinancialProviderIntent($db->tenant,3,Method::Credit,'DP-4','key4','hash');
        self::assertTrue($journal->stillMatches($p4->candidates[0],$expected));
        self::assertFalse($journal->stillMatches($p4->candidates[0],new FinancialProviderIntent($db->tenant,3,Method::Credit,'DP-4','other','hash')));
        $db->store("UPDATE public.provider_operations SET attempt_count=3 WHERE id=4");
        self::assertFalse($journal->stillMatches($p4->candidates[0],$expected));
        $db->context->clear();
        $db->context->bind(7);
        $this->expectException(InvalidArgumentException::class);
        $page(0);
    }

    public function test_reacquiring_the_same_tenant_cannot_revive_an_old_deposit_recovery_candidate(): void
    {
        $db = new OfflineProviderDatabase();
        $db->store("INSERT INTO public.provider_operations (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,provider_ref,attempt_count,last_attempt_at) VALUES (1,7,3,'creditPlayer','DP-1','key','hash','PENDING',NULL,0,NULL)");
        $scan = new TenantProviderRecoveryScan($db->snapshot);
        $asOf = new DateTimeImmutable('2026-09-01T12:00:00Z');
        $stale = $scan->page($db->tenant, 3, Method::Credit, 0, 1, $asOf, 60, 1)->candidates[0];

        $db->context->clear();
        $currentTenant = $db->context->bind($db->tenant->value);
        $intent = new FinancialProviderIntent($currentTenant, 3, Method::Credit, 'DP-1', 'key', 'hash');
        $journal = new TenantProviderJournalReader($db->connection, $db->context);
        self::assertFalse($journal->stillMatches($stale, $intent));

        $current = $scan->page($currentTenant, 3, Method::Credit, 0, 1, $asOf, 60, 1)->candidates[0];
        self::assertTrue($journal->stillMatches($current, $intent));
    }

    public function test_scan_and_recheck_bind_recovery_to_the_original_phase_a_instant(): void
    {
        $db = new OfflineProviderDatabase();
        $asOf = new DateTimeImmutable('2026-09-01T10:00:00.000000Z');
        $db->store("INSERT INTO public.provider_operations
            (id,tenant_id,integration_id,operation_type,transaction_ref,idempotency_key,payload_hash,status,attempt_count,created_at)
            VALUES (1,7,3,'creditPlayer','DP-1','key','hash','PENDING',0,'2026-09-01T10:00:00.000001Z'),
                   (2,7,3,'creditPlayer','DP-2','key2','hash','PENDING',0,'2026-09-01T13:00:00+03:00')");
        $scan = new TenantProviderRecoveryScan($db->snapshot);
        $first = $scan->page($db->tenant, 3, Method::Credit, 0, 1, $asOf, 60, 0);
        self::assertSame([], $first->candidates);
        self::assertSame(1, $first->continueAfterJournalId);
        $page = $scan->page($db->tenant, 3, Method::Credit, 1, 1, $asOf, 60, 0);
        [$candidate] = $page->candidates;
        self::assertEquals($asOf, $candidate->createdAt);
        $journal = new TenantProviderJournalReader($db->connection, $db->context);
        $intent = new FinancialProviderIntent($db->tenant, 3, Method::Credit, 'DP-2', 'key2', 'hash');
        self::assertTrue($journal->stillMatches($candidate, $intent));
        $db->store("UPDATE public.provider_operations SET created_at='2026-09-01T09:59:59.999999Z' WHERE id=2");
        self::assertFalse($journal->stillMatches($candidate, $intent));
        $db->store("UPDATE public.provider_operations SET status='AMBIGUOUS', attempt_count=1,
            last_attempt_at='2026-09-01T09:59:59.999998Z' WHERE id=2");
        $this->expectException(\UnexpectedValueException::class);
        $scan->page($db->tenant, 3, Method::Credit, 1, 1, $asOf, 60, 0);
    }

    public function test_failed_publish_retry_budget_and_unknown_dispatch_do_not_show_completion(): void
    {
        $db = new OfflineProviderDatabase();
        $id = '70000000-0000-4000-8000-000000000002';
        $db->store("INSERT INTO public.outbox_messages (tenant_id,event_id,event_type,resource_type,resource_id,resource_version,schema_version,status,attempt_count,created_at,available_at,published_at) VALUES (7,?,'deposit.confirmed','deposit',2,3,1,'FAILED',1,'2026-09-01T00:00:00Z','2026-09-02T00:00:00Z',NULL)",[$id]);
        $read = new TenantOutboxReader($db->snapshot);
        $failed = $read->observe($db->tenant,$id);
        self::assertNotNull($failed);
        $at = new DateTimeImmutable('2026-09-02T00:00:00Z');
        self::assertSame(Publish::NotDue, $failed->reviewDispatch($failed,$at->modify('-1 microsecond'),Dispatch::DispatchFailed,2));
        self::assertSame(Publish::RetryAfterBackoff, $failed->reviewDispatch($failed,$at,Dispatch::DispatchFailed,2));
        self::assertSame(Publish::DeadLetterAndAlert, $failed->reviewDispatch($failed,$at,Dispatch::DispatchFailed,1));
        self::assertSame(Publish::DeliveryUncertain, $failed->reviewDispatch($failed,$at,Dispatch::OutcomeUnknown,1));
    }

    public function test_creation_replay_cannot_promote_cached_success_without_permanent_binding(): void
    {
        self::assertSame(Replay::MissingPermanentBinding,(new ProviderReplayObservation(Claim::ResponseStatusRecorded,201,null,null))->reviewResourceCreation('checkout_session'));
        self::assertSame(Replay::TerminalResponseRecorded,(new ProviderReplayObservation(Claim::ResponseStatusRecorded,422,null,null))->reviewResourceCreation('checkout_session'));
        self::assertSame(Replay::ConflictingIntent,(new ProviderReplayObservation(Claim::PayloadMismatch,null,'checkout_session',9))->reviewResourceCreation('checkout_session'));
        self::assertSame(Replay::ConflictingIntent,(new ProviderReplayObservation(Claim::Expired,null,'deposit',9))->reviewResourceCreation('checkout_session'));
    }
}
