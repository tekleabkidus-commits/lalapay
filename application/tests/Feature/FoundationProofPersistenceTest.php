<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use Illuminate\Database\Connection;
use Illuminate\Database\Events\TransactionCommitted;
use Illuminate\Database\QueryException;
use Illuminate\Database\SQLiteConnection;
use Illuminate\Events\Dispatcher;
use PDO;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\Attributes\RequiresPhpExtension;
use PHPUnit\Framework\TestCase;
use Psr\Log\LoggerInterface;
use Psr\Log\NullLogger;
use Tests\Support\Foundation\FoundationProofObserver;
use Tests\Support\Foundation\RecordFoundationProof;
use Tests\Support\Foundation\RecordFoundationProofHandler;
use UnexpectedValueException;

/** Local persistence only. PostgreSQL roles, types and DDL have their own gated run sheet. */
#[RequiresPhpExtension('pdo_sqlite')]
final class FoundationProofPersistenceTest extends TestCase
{
    private string $directory;
    private SQLiteConnection $writer;
    private SQLiteConnection $reader;
    private TenantContext $context;
    private RecordFoundationProof $command;
    private FoundationProofObserver $observer;

    protected function setUp(): void
    {
        $this->directory = sys_get_temp_dir().'/foundation-proof-'.bin2hex(random_bytes(12));
        self::assertTrue(mkdir($this->directory, 0700));
        $this->writer = $this->connection();
        $this->writer->unprepared(<<<'SQL'
            CREATE TABLE e0_test.probe_records (
                id INTEGER PRIMARY KEY, tenant_id INTEGER NOT NULL, probe_ref TEXT NOT NULL UNIQUE, correlation_id TEXT NOT NULL
            );
            CREATE TABLE public.audit_events (
                tenant_id INTEGER NOT NULL, actor_type TEXT, actor_id INTEGER, action TEXT, entity_type TEXT, entity_id INTEGER,
                after_value TEXT, correlation_id TEXT
            );
            CREATE TABLE public.outbox_messages (
                tenant_id INTEGER NOT NULL, event_id TEXT NOT NULL UNIQUE, event_type TEXT, schema_version INTEGER,
                resource_type TEXT, resource_id INTEGER, resource_version INTEGER, payload TEXT, status TEXT DEFAULT 'PENDING'
            );
            SQL);
        $this->reader = $this->connection();
        $this->reader->statement('PRAGMA query_only = ON');
        $this->context = new TenantContext();
        $this->context->bind(17);
        $this->command = new RecordFoundationProof('00000000-0000-4000-8000-000000000001',
            '00000000-0000-4000-8000-000000000002', CorrelationId::mint());
        $this->observer = new FoundationProofObserver($this->reader, $this->context);
    }

    protected function tearDown(): void
    {
        $this->writer->disconnect();
        $this->reader->disconnect();
        foreach (glob($this->directory.'/*') ?: [] as $file) {
            unlink($file);
        }
        rmdir($this->directory);
    }

    private function connection(): SQLiteConnection
    {
        $pdo = new PDO('sqlite:'.$this->directory.'/main');
        foreach (['public', 'e0_test'] as $schema) {
            $statement = $pdo->prepare("ATTACH DATABASE ? AS $schema");
            $statement->execute([$this->directory.'/'.$schema]);
        }
        return new SQLiteConnection($pdo);
    }

    public function test_committed_facts_are_visible_from_an_independent_read_only_connection(): void
    {
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::once())->method('info')->willReturnCallback(function ($message, $context): void {
            self::assertSame('foundation.proof.recorded', $message);
            self::assertSame($this->command->correlationId, $context['diagnostic']->correlationId);
            self::assertSame(17, $this->observer->confirm($this->command)->record->tenantId->value);
        });
        $receipt = (new RecordFoundationProofHandler($this->writer, $this->context, $logger))->handle($this->command);
        $observed = $this->observer->confirm($this->command);

        self::assertEquals($receipt, $observed);
        self::assertSame([1, 1, 1], $this->counts());
        self::assertSame('PENDING', $this->reader->scalar('SELECT status FROM public.outbox_messages'));
        $this->context->clear();
        $this->context->bind(18);
        $this->expectException(UnexpectedValueException::class);
        $this->observer->confirm($this->command);
    }

    public function test_original_command_confirms_a_commit_when_no_receipt_reaches_the_caller(): void
    {
        $events = new Dispatcher();
        $events->listen(TransactionCommitted::class, static function (): never {
            throw new \RuntimeException('Synthetic failure after SQLite commit');
        });
        $this->writer->setEventDispatcher($events);
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::never())->method('info');

        try {
            (new RecordFoundationProofHandler($this->writer, $this->context, $logger))->handle($this->command);
            self::fail('The caller should not receive the receipt');
        } catch (\RuntimeException $error) {
            self::assertSame('Synthetic failure after SQLite commit', $error->getMessage());
        }
        $this->writer->disconnect();
        $receipt = $this->observer->confirm($this->command);
        self::assertSame($this->command->eventId, $receipt->eventId);
        self::assertSame($this->command->correlationId, $receipt->record->correlationId);
        self::assertSame([1, 1, 1], $this->counts());
    }

    public function test_same_numeric_tenant_in_a_new_execution_cannot_receive_the_old_read(): void
    {
        (new RecordFoundationProofHandler($this->writer, $this->context, new NullLogger()))->handle($this->command);
        $this->writer->statement('ALTER TABLE e0_test.probe_records RENAME TO stored_probes');
        $this->writer->statement('CREATE VIEW e0_test.probe_records AS
            SELECT id, tenant_id, probe_ref, rebind_context(correlation_id) AS correlation_id FROM stored_probes');
        $this->reader->getPdo()->sqliteCreateFunction('rebind_context', function (string $correlation): string {
            $this->context->clear();
            $this->context->bind(17);
            return $correlation;
        });
        $this->expectException(\LogicException::class);
        $this->expectExceptionMessage('execution unit has ended');
        $this->observer->confirm($this->command);
    }

    /** @return iterable<string, array{string, int, bool}> */
    public static function receiptBoundaries(): iterable
    {
        yield 'tenant changed by commit listener' => ['commit', 18, false];
        yield 'same tenant rebound while delivering diagnostic' => ['log', 17, false];
        yield 'tenant replaced before diagnostic failure' => ['log', 18, true];
    }

    #[DataProvider('receiptBoundaries')]
    public function test_ended_execution_cannot_receive_an_already_committed_receipt(
        string $boundary, int $nextTenant, bool $loggerFails,
    ): void {
        $rebind = function () use ($nextTenant): void {
            $this->context->clear();
            $this->context->bind($nextTenant);
        };
        $logger = $this->createMock(LoggerInterface::class);
        if ($boundary === 'commit') {
            $events = new Dispatcher();
            $events->listen(TransactionCommitted::class, $rebind);
            $this->writer->setEventDispatcher($events);
            $logger->expects(self::never())->method('info');
        } else {
            $logger->expects(self::once())->method('info')->willReturnCallback(
                static function () use ($rebind, $loggerFails): void {
                    $rebind();
                    if ($loggerFails) {
                        throw new \RuntimeException('Synthetic diagnostic failure');
                    }
                },
            );
        }

        try {
            (new RecordFoundationProofHandler($this->writer, $this->context, $logger))->handle($this->command);
            self::fail('Committed receipt crossed an execution boundary');
        } catch (TenantMismatchException|\LogicException $error) {
            self::assertInstanceOf($nextTenant === 17 ? \LogicException::class
                : TenantMismatchException::class, $error);
            self::assertNull($error->getPrevious());
        }
        self::assertSame([1, 1, 1], $this->counts());
        $this->context->clear();
        $this->context->bind(17);
        self::assertSame($this->command->eventId, $this->observer->confirm($this->command)->eventId);
    }

    public static function faultTables(): iterable
    {
        yield 'first insert' => ['e0_test.probe_records'];
        yield 'second insert' => ['public.audit_events'];
        yield 'third insert' => ['public.outbox_messages'];
    }

    #[DataProvider('faultTables')]
    public function test_failed_write_rolls_back_all_facts(string $table): void
    {
        [$schema, $name] = explode('.', $table);
        $this->writer->unprepared("CREATE TRIGGER $schema.reject_insert BEFORE INSERT ON $name
            BEGIN SELECT RAISE(ABORT, 'fixture insert rejected'); END;");
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::never())->method('info');
        try {
            (new RecordFoundationProofHandler($this->writer, $this->context, $logger))->handle($this->command);
            self::fail('Expected a write failure');
        } catch (QueryException $error) {
            self::assertStringContainsString('fixture insert rejected', $error->getMessage());
        }
        self::assertSame([0, 0, 0], $this->counts());
        $this->expectException(UnexpectedValueException::class);
        $this->observer->confirm($this->command);
    }

    private function counts(): array
    {
        return array_map(fn (string $table) => $this->reader->scalar("SELECT count(*) FROM $table"),
            ['e0_test.probe_records', 'public.audit_events', 'public.outbox_messages']);
    }

    public static function inconsistentFacts(): iterable
    {
        yield 'missing audit' => ['DELETE FROM public.audit_events'];
        yield 'wrong probe correlation' => ["UPDATE e0_test.probe_records SET correlation_id = 'different'"];
        yield 'mismatched actor' => ["UPDATE public.audit_events SET actor_id = 99"];
        yield 'different audit reference' => ["UPDATE public.audit_events SET after_value = '{}'"];
        yield 'duplicate audit' => ['INSERT INTO public.audit_events SELECT * FROM public.audit_events'];
        yield 'duplicate resource event' => ["INSERT INTO public.outbox_messages SELECT tenant_id, 'other', event_type,
            schema_version, resource_type, resource_id, resource_version, payload, status FROM public.outbox_messages"];
        yield 'event on another resource' => ['UPDATE public.outbox_messages SET resource_id = 55'];
        yield 'outbox from another tenant' => ['UPDATE public.outbox_messages SET tenant_id = 18'];
        yield 'unexpected schema' => ['UPDATE public.outbox_messages SET schema_version = 2'];
        yield 'extra payload key' => ["UPDATE public.outbox_messages SET payload = json_set(payload, '$.other', 'x')"];
    }

    #[DataProvider('inconsistentFacts')]
    public function test_partial_duplicate_or_mismatched_records_require_investigation(string $sql): void
    {
        (new RecordFoundationProofHandler($this->writer, $this->context, new NullLogger()))->handle($this->command);
        $this->writer->statement($sql);
        $this->expectException(UnexpectedValueException::class);
        $this->observer->confirm($this->command);
    }

    public function test_unavailable_storage_propagates_database_failure(): void
    {
        $this->writer->statement('DROP TABLE public.audit_events');
        $this->expectException(\PDOException::class);
        $this->observer->confirm($this->command);
    }

    public function test_confirmation_refuses_an_existing_transaction(): void
    {
        $this->reader->beginTransaction();
        try {
            $this->expectException(\LogicException::class);
            $this->expectExceptionMessage('fresh observation');
            $this->observer->confirm($this->command);
        } finally {
            $this->reader->rollBack();
        }
    }

    public function test_confirmation_refuses_a_transaction_started_directly_on_the_primary_pdo(): void
    {
        $pdo = $this->reader->getPdo();
        $pdo->beginTransaction();
        try {
            self::assertSame(0, $this->reader->transactionLevel());
            $this->expectException(\LogicException::class);
            $this->expectExceptionMessage('fresh observation');
            $this->observer->confirm($this->command);
        } finally {
            $pdo->rollBack();
        }
    }

    public function test_missing_context_rejects_before_a_read(): void
    {
        $this->context->clear();
        $db = $this->createMock(Connection::class);
        $db->expects(self::never())->method('getPdo');
        $this->expectException(MissingTenantContextException::class);
        (new FoundationProofObserver($db, $this->context))->confirm($this->command);
    }
}
