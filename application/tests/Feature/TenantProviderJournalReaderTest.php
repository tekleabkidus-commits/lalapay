<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as Method;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus as Status;
use App\Modules\ProviderIntegrations\Infrastructure\Repositories\TenantProviderJournalReader;
use Illuminate\Database\SQLiteConnection;
use LogicException;
use PDO;
use PHPUnit\Framework\TestCase;

final class TenantProviderJournalReaderTest extends TestCase
{
    private PDO $pdo;
    private TenantContext $context;
    private TenantProviderJournalReader $reader;

    protected function setUp(): void
    {
        $this->pdo = new PDO('sqlite::memory:');
        $this->pdo->exec(<<<'SQL'
            ATTACH DATABASE ':memory:' AS public;
            CREATE TABLE public.provider_operations (
                id INTEGER, tenant_id INTEGER, integration_id INTEGER, operation_type TEXT COLLATE NOCASE,
                transaction_ref TEXT COLLATE NOCASE, idempotency_key TEXT COLLATE NOCASE, payload_hash TEXT COLLATE NOCASE,
                status TEXT, provider_ref TEXT);
            INSERT INTO public.provider_operations VALUES
                (1,7,3,'creditPlayer','ref','key','hash','AMBIGUOUS',NULL),
                (1,8,3,'creditPlayer','ref','key','hash','FAILED',NULL),
                (1,7,4,'creditPlayer','ref','key','hash','IN_FLIGHT',NULL),
                (2,7,3,'creditPlayer','ref','key','hash','SUCCESS','sample'),
                (3,7,3,'creditPlayer','ref','key','hash','SUCCESS',char(9)),
                (4,7,3,'creditPlayer','ref','key','hash','success','sample'),
                (5,7,3,'creditPlayer','ref','key','hash','PENDING',NULL),
                (6,7,3,'creditPlayer','ref','key','hash','PENDING',NULL),
                (6,7,3,'creditPlayer','ref','key','hash','SUCCESS','sample'),
                (7,7,3,'creditPlayer','ref','key',NULL,'SUCCESS','sample');
            PRAGMA query_only=ON;
            SQL);
        $this->context = new TenantContext();
        $this->context->bind(7);
        $this->reader = new TenantProviderJournalReader(new SQLiteConnection($this->pdo), $this->context);
    }

    private function intent(int $integration = 3, Method $method = Method::Credit, string $ref = 'ref', string $key = 'key', string $hash = 'hash'): FinancialProviderIntent
    {
        return new FinancialProviderIntent($this->context->current(), $integration, $method, $ref, $key, $hash);
    }

    public function test_marker_belongs_to_one_tenant_integration_and_exact_immutable_content(): void
    {
        self::assertSame(Status::Ambiguous, $this->reader->observe(1, $this->intent()));
        self::assertSame(Status::InFlight, $this->reader->observe(1, $this->intent(integration: 4)));
        self::assertNull($this->reader->observe(1, $this->intent(integration: 5)));
        foreach ([$this->intent(ref: 'Ref'), $this->intent(key: 'Key'), $this->intent(hash: 'Hash'), $this->intent(method: Method::Hold)] as $other) {
            self::assertNull($this->reader->observe(1, $other));
        }
        $original = $this->intent();
        $this->context->clear();
        $this->context->bind(8);
        self::assertSame(Status::Failed, $this->reader->observe(1, $this->intent()));
        self::assertNull($this->reader->observe(2, $this->intent()));
        $this->context->clear();
        $this->context->bind(7);
        $this->expectException(LogicException::class);
        $this->reader->observe(1, $original);
    }

    public function test_missing_ambiguous_or_malformed_storage_and_uncommitted_changes_cannot_supply_a_marker(): void
    {
        self::assertSame(Status::Success, $this->reader->observe(2, $this->intent()));
        self::assertSame(Status::Pending, $this->reader->observe(5, $this->intent()));
        foreach ([0, 3, 4, 6, 7, 8] as $id) {
            self::assertNull($this->reader->observe($id, $this->intent()));
        }
        $this->pdo->exec("PRAGMA query_only=OFF; BEGIN; UPDATE public.provider_operations SET status='SUCCESS', provider_ref='test'");
        self::assertNull($this->reader->observe(1, $this->intent()));
        $this->pdo->exec('ROLLBACK; DROP TABLE public.provider_operations; PRAGMA query_only=ON');
        self::assertNull($this->reader->observe(1, $this->intent()));
        self::assertFalse($this->pdo->inTransaction());
    }
}
