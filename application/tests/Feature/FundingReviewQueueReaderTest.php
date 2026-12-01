<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Clock\Clock;
use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\FundingRequests\Infrastructure\Repositories\FundingReviewQueueReader;
use DateTimeImmutable;
use Illuminate\Database\SQLiteConnection;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class FundingReviewQueueReaderTest extends TestCase
{
    private PDO $pdo;
    private TenantContext $context;
    private FundingReviewQueueReader $reader;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec("ATTACH DATABASE ':memory:' AS public");
        $this->pdo->exec('CREATE TABLE public.float_funding_requests
            (id INTEGER PRIMARY KEY, tenant_id INTEGER, status TEXT, created_at TEXT, review_sla_at TEXT)');
        $this->context = new TenantContext();
        $clock = $this->createStub(Clock::class);
        $clock->method('now')->willReturn(new DateTimeImmutable('2026-10-01T12:00:00.100000Z'));
        $snapshot = new TenantReadSnapshot(new SQLiteConnection($this->pdo), $this->context);
        $this->reader = new FundingReviewQueueReader($snapshot, $clock);
    }

    private function row(int $tenant, string $status, string $created, string $deadline): void
    {
        $this->pdo->prepare('INSERT INTO public.float_funding_requests
            (tenant_id, status, created_at, review_sla_at) VALUES (?, ?, ?, ?)')->execute([$tenant, $status, $created, $deadline]);
    }

    public function testStoredDeadlineAndTenantBoundOpenQueue(): void
    {
        $this->row(1, 'SUBMITTED', '2026-10-01T12:00:00Z', '2026-10-01T12:00:00.100000Z');
        $this->row(1, 'APPROVED', '2026-10-01T13:59:59.900000+03:00', '2026-10-01T14:59:59+03:00');
        $this->row(1, 'UNDER_REVIEW', '2026-10-01T11:20:00Z', '2026-10-01T13:00:00Z');
        foreach (['WITHDRAWN', 'REJECTED', 'EXECUTED'] as $closed) {
            $this->row(1, $closed, '2025-01-01T00:00:00Z', '2025-01-01T01:00:00Z');
        }
        $this->row(2, 'APPROVED', '2026-10-01T10:00:00Z', '2026-10-01T11:00:00Z');
        $this->pdo->exec('PRAGMA query_only = ON');
        $this->context->bind(1);
        self::assertSame(['depth' => 3, 'oldest_open_seconds' => 3600, 'past_review_deadline' => 1], $this->reader->observe(3));
        self::assertNull($this->reader->observe(2));
        $this->context->clear();
        $this->context->bind(2);
        self::assertSame(['depth' => 1, 'oldest_open_seconds' => 7200, 'past_review_deadline' => 1], $this->reader->observe(1));
        $this->context->clear();
        $this->context->bind(3);
        self::assertSame(['depth' => 0, 'oldest_open_seconds' => null, 'past_review_deadline' => 0], $this->reader->observe(1));
    }

    public static function inconsistentTimes(): array
    {
        return [
            ['2026-10-01T11:00:00Z', 'not-a-date'],
            ['2026-10-01T12:00:01Z', '2026-10-01T15:00:00Z'],
            ['2026-10-01T11:00:00Z', '2026-10-01T10:00:00Z'],
            ['2026-10-01 11:00:00', '2026-10-01T12:00:00Z'],
        ];
    }

    #[DataProvider('inconsistentTimes')]
    public function testMalformedOrFutureRowWithholdsMetrics(string $created, string $deadline): void
    {
        $this->row(1, 'SUBMITTED', $created, $deadline);
        $this->pdo->exec('PRAGMA query_only = ON');
        $this->context->bind(1);
        self::assertNull($this->reader->observe(5));
    }

    public function testUnboundReaderCannotReport(): void
    {
        $this->expectException(MissingTenantContextException::class);
        $this->reader->observe(1);
    }
}
