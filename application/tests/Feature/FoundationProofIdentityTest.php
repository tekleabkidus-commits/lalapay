<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantMismatchException;
use Illuminate\Database\ConnectionInterface;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use Psr\Log\LoggerInterface;
use Tests\Support\Foundation\FixtureLoader;
use Tests\Support\Foundation\RecordFoundationProof;
use Tests\Support\Foundation\RecordFoundationProofHandler;
use Tests\TestCase;

/** Inert RETURNING projections and transaction callbacks. No database connection is opened. */
final class FoundationProofIdentityTest extends TestCase
{
    private function command(): RecordFoundationProof
    {
        return new RecordFoundationProof('00000000-0000-4000-8000-000000000001',
            '00000000-0000-4000-8000-000000000002', CorrelationId::mint());
    }

    public static function malformedKeys(): iterable
    {
        yield 'boolean record key' => [true, 17];
        yield 'float record key' => [9.0, 17];
        yield 'signed padded record key' => [' +9 ', '17'];
        yield 'leading zero record key' => ['09', 17];
        yield 'integer overflow' => [(string) PHP_INT_MAX.'0', 17];
        yield 'float tenant key' => [9, 17.0];
    }

    #[DataProvider('malformedKeys')]
    public function test_invalid_insert_receipt_never_reaches_audit_or_outbox(mixed $id, mixed $tenant): void
    {
        $command = $this->command();
        $context = new TenantContext();
        $context->bind(17);
        $db = $this->createMock(ConnectionInterface::class);
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)
            ->willReturnCallback(static fn ($operation) => $operation());
        $db->expects(self::once())->method('selectOne')->willReturn((object) ['id' => $id, 'tenant_id' => $tenant,
            'probe_ref' => $command->probeRef, 'correlation_id' => $command->correlationId->value]);
        $db->expects(self::never())->method('insert');
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::never())->method('info');
        $this->expectException(TenantMismatchException::class);
        (new RecordFoundationProofHandler($db, $context, $logger))->handle($command);
    }

    public function test_canonical_bigint_text_survives_both_ownership_queries_and_writes(): void
    {
        $command = $this->command();
        $context = new TenantContext();
        $owner = $context->bind(17);
        $db = $this->createMock(ConnectionInterface::class);
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)
            ->willReturnCallback(static fn ($operation) => $operation());
        $db->expects(self::exactly(3))->method('selectOne')->willReturnCallback(
            static function ($sql, $bindings) use ($command) {
                if (str_starts_with($sql, 'INSERT')) {
                    return (object) ['id' => (string) PHP_INT_MAX, 'tenant_id' => '17',
                        'probe_ref' => $command->probeRef, 'correlation_id' => $command->correlationId->value];
                }
                self::assertSame([17, PHP_INT_MAX, $command->probeRef], $bindings);
                return (object) ['correlation_id' => $command->correlationId->value];
            });
        $db->expects(self::exactly(2))->method('insert')->willReturnCallback(static function ($sql, $bindings) {
            $resourceIndex = str_contains($sql, 'audit_events') ? 1 : 2;
            self::assertSame(PHP_INT_MAX, $bindings[$resourceIndex]);
            return true;
        });
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::once())->method('info');
        $result = (new RecordFoundationProofHandler($db, $context, $logger))->handle($command);
        self::assertSame(PHP_INT_MAX, $result->record->id);
        self::assertSame($owner, $result->record->tenantId);
    }

    public static function ownershipChanges(): iterable
    {
        yield 'before transaction callback' => [0, 0];
        yield 'during state receipt' => [1, 0];
        yield 'during audit ownership read' => [2, 0];
        yield 'during audit append' => [3, 1];
        yield 'during outbox ownership read' => [4, 1];
        yield 'during outbox append' => [5, 2];
    }

    #[DataProvider('ownershipChanges')]
    public function test_rebound_execution_stops_the_remaining_steps_without_success(int $changeAt, int $inserts): void
    {
        $command = $this->command();
        $context = new TenantContext();
        $context->bind(17);
        $step = 0;
        $checkpoint = static function () use ($context, &$step, $changeAt): void {
            if ($step++ === $changeAt) {
                $context->clear();
                $context->bind(17);
            }
        };
        $db = $this->createMock(ConnectionInterface::class);
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)
            ->willReturnCallback(static function ($operation) use ($checkpoint) { $checkpoint(); return $operation(); });
        $db->method('selectOne')->willReturnCallback(static function () use ($checkpoint, $command) {
            $checkpoint();
            return (object) ['id' => '9007199254740993', 'tenant_id' => '17', 'probe_ref' => $command->probeRef,
                'correlation_id' => $command->correlationId->value];
        });
        $db->expects(self::exactly($inserts))->method('insert')->willReturnCallback(static function () use ($checkpoint) {
            $checkpoint();
            return true;
        });
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::never())->method('info');
        try {
            (new RecordFoundationProofHandler($db, $context, $logger))->handle($command);
            self::fail('Expected the ended execution to stop the proof.');
        } catch (LogicException $error) {
            self::assertSame('Tenant execution unit has ended.', $error->getMessage());
            self::assertSame($changeAt + 1, $step);
            self::assertSame(17, $context->current()->value);
        }
    }

    public static function invalidFixtureIdentities(): iterable
    {
        yield 'boolean first tenant' => [true, null, 0];
        yield 'float first tenant' => [17.0, null, 0];
        yield 'signed second tenant' => ['17', '+18', 1];
        yield 'duplicate second tenant' => [17, '17', 1];
    }

    #[DataProvider('invalidFixtureIdentities')]
    public function test_fixture_audit_requires_distinct_exact_inserted_identities(mixed $a, mixed $b, int $audits): void
    {
        $context = new TenantContext();
        $db = $this->createMock(ConnectionInterface::class);
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)
            ->willReturnCallback(static fn ($operation) => $operation());
        $db->expects(self::exactly($audits + 3))->method('selectOne')->willReturn(
            (object) ['database' => 'synthetic_disposable', 'role' => 'fixture_loader', 'session_role' => 'fixture_loader'],
            (object) ['code' => 'ETB', 'minor_units' => 2], (object) ['id' => $a], (object) ['id' => $b]);
        $db->expects(self::exactly($audits))->method('insert')->willReturn(true);
        try {
            (new FixtureLoader($db, $context))->load('synthetic_disposable', 'fixture_loader', $this->command());
            self::fail('Expected rejection of the fixture identity.');
        } catch (LogicException) {
            self::assertNull($context->currentOrNull());
        }
    }
}
