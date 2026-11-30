<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Diagnostics\DiagnosticContext;
use App\Kernel\Errors\MissingTenantContextException;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Kernel\Tenancy\TenantMismatchException;
use Illuminate\Database\ConnectionInterface;
use Psr\Log\LoggerInterface;
use Tests\Support\Foundation\{RecordFoundationProof,RecordFoundationProofHandler,ProbeRepository,ProbeRecord,ProofAuditWriter,ProofOutboxWriter,ProofCommittedButDiagnosticFailed,FixtureLoader};
use Tests\TestCase;

/** Protocol/SQL-shape tests only. Mocks cannot prove commit, rollback, grants or PostgreSQL syntax. */
final class FoundationProofTest extends TestCase
{
    private function command(): RecordFoundationProof
    {
        return new RecordFoundationProof('00000000-0000-4000-8000-000000000001', '00000000-0000-4000-8000-000000000002', CorrelationId::mint());
    }

    public function test_missing_context_rejects_before_any_connection_call(): void
    {
        $db = $this->createMock(ConnectionInterface::class);
        $db->expects(self::never())->method('transaction');
        $db->expects(self::never())->method('selectOne');
        $this->expectException(MissingTenantContextException::class);
        (new RecordFoundationProofHandler($db, new TenantContext(), $this->createStub(LoggerInterface::class)))->handle($this->command());
    }

    public function test_transaction_protocol_preserves_owned_identity_and_correlation_and_logs_after_return(): void
    {
        $command = $this->command(); $context = new TenantContext(); $context->bind(17);
        $db = $this->createMock(ConnectionInterface::class); $inside = false; $calls = [];
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)->willReturnCallback(
            function ($operation) use (&$inside) { $inside = true; $result = $operation(); $inside = false; return $result; });
        $db->expects(self::exactly(3))->method('selectOne')->willReturnCallback(function ($sql, $values, $read) use (&$inside, &$calls, $command) {
            self::assertTrue($inside); self::assertFalse($read); $calls[] = $sql;
            if (str_starts_with($sql, 'INSERT')) {
                self::assertSame([17, $command->probeRef, $command->correlationId->value], $values);
                return (object) ['id' => 9, 'tenant_id' => 17, 'probe_ref' => $command->probeRef, 'correlation_id' => $command->correlationId->value];
            }
            self::assertStringContainsString('WHERE tenant_id = ? AND id = ? AND probe_ref = ?::uuid', $sql);
            self::assertSame([17, 9, $command->probeRef], $values);
            return (object) ['correlation_id' => $command->correlationId->value];
        });
        $db->expects(self::exactly(2))->method('insert')->willReturnCallback(function ($sql, $values) use (&$inside, &$calls, $command) {
            self::assertTrue($inside); $calls[] = $sql;
            self::assertStringNotContainsString('transaction_state_events', $sql);
            if (str_contains($sql, 'audit_events')) {
                self::assertStringContainsString("'SYSTEM', NULL", $sql);
                self::assertSame([17, 9, json_encode(['probe_ref' => $command->probeRef]), $command->correlationId->value], $values);
            } else {
                self::assertStringNotContainsString('correlation_id', $sql);
                self::assertSame([17, $command->eventId, 9, json_encode(['probe_ref' => $command->probeRef, 'correlation_id' => $command->correlationId->value])], $values);
            }
            return true;
        });
        $logger = $this->createMock(LoggerInterface::class);
        $logger->expects(self::once())->method('info')->willReturnCallback(function ($message, $data) use (&$inside, $command) {
            self::assertFalse($inside); self::assertSame('foundation.proof.recorded', $message);
            self::assertSame(17, $data['diagnostic']->tenantId->value);
            self::assertSame($command->correlationId, $data['diagnostic']->correlationId);
        });
        $result = (new RecordFoundationProofHandler($db, $context, $logger))->handle($command);
        self::assertSame($command->eventId, $result->eventId);
        self::assertSame($command->correlationId, $result->record->correlationId);
        self::assertCount(5, $calls);
    }

    public function test_foreign_and_forged_resources_cannot_reach_either_writer(): void
    {
        $context = new TenantContext(); $context->bind(17); $command = $this->command();
        $db = $this->createMock(ConnectionInterface::class);
        $db->expects(self::never())->method('insert');
        $db->expects(self::exactly(2))->method('selectOne')->willReturn(null);
        $records = new ProbeRepository($db, $context);
        foreach ([18, 17] as $tenant) {
            $record = new ProbeRecord(9, TenantId::fromInt($tenant), $command->probeRef, $command->correlationId);
            foreach ([new ProofAuditWriter($db, $records), new ProofOutboxWriter($db, $records)] as $writer) {
                try { $writer->record($record, $command->eventId); self::fail('Foreign/forged identity was accepted'); }
                catch (TenantMismatchException) { self::assertTrue(true); }
            }
        }
    }

    public function test_transaction_exception_never_logs_success_or_retries(): void
    {
        $context = new TenantContext(); $context->bind(17);
        $db = $this->createMock(ConnectionInterface::class); $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)->willThrowException(new \RuntimeException('Synthetic uncertain transaction outcome'));
        $logger = $this->createMock(LoggerInterface::class); $logger->expects(self::never())->method('info');
        $this->expectExceptionMessage('Synthetic uncertain transaction outcome');
        (new RecordFoundationProofHandler($db, $context, $logger))->handle($this->command());
    }

    public function test_normal_boot_has_no_proof_route_command_registration_or_configured_database_connection(): void
    {
        self::assertFalse($this->app->bound(RecordFoundationProofHandler::class));
        self::assertSame([], config('database.connections'));
        foreach ($this->app['router']->getRoutes() as $route) {
            self::assertStringNotContainsString('FoundationProof', $route->getActionName());
            self::assertStringNotContainsString('probe', $route->uri());
        }
        foreach (array_keys(\Illuminate\Support\Facades\Artisan::all()) as $name) {
            self::assertStringNotContainsString('proof', $name);
        }
        self::assertSame([], glob(database_path('migrations/*probe*')));
    }

    public function test_loader_rejects_application_or_migration_identity_before_io(): void
    {
        $db = $this->createMock(ConnectionInterface::class); $db->expects(self::never())->method('selectOne');
        $runRolePrefix = 'lp_'.str_repeat('a', 32).'_';
        foreach (['app_rw','app_ro','app_migrate','postgres', $runRolePrefix.'admin', $runRolePrefix.'migrate',
            $runRolePrefix.'rw', $runRolePrefix.'ro', $runRolePrefix.'catalog', $runRolePrefix.'trigger'] as $role) {
            try { (new FixtureLoader($db, new TenantContext()))->load('synthetic_disposable', $role, $this->command()); self::fail('Disallowed loader role'); }
            catch (\InvalidArgumentException) { self::assertTrue(true); }
        }
    }

    public function test_run_specific_loader_must_belong_to_the_exact_disposable_database(): void
    {
        $run = 'lp_'.str_repeat('a', 32);
        $other = 'lp_'.str_repeat('b', 32);
        $db = $this->createMock(ConnectionInterface::class);
        $db->expects(self::never())->method('transaction');
        foreach ([[$run, $other.'_loader'], [$run, 'fixture_loader'], ['synthetic_disposable', $run.'_loader'],
            [$run, $run.'_catalog'], [$run, $run.'_trigger'], [$run, $run.'_other_loader']] as [$database, $role]) {
            try {
                (new FixtureLoader($db, new TenantContext()))->load($database, $role, $this->command());
                self::fail('Unexpected database and loader pair.');
            } catch (\InvalidArgumentException) {
                self::assertTrue(true);
            }
        }
    }

    public function test_loader_stops_before_catalog_or_writes_when_the_role_catalog_rejects_a_login(): void
    {
        $db = $this->createMock(ConnectionInterface::class);
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)
            ->willReturnCallback(static fn ($operation) => $operation());
        $db->expects(self::once())->method('selectOne')->willReturnCallback(
            static function (string $sql, array $bindings, bool $useReadPdo) {
                self::assertStringContainsString('pg_catalog.pg_has_role', $sql);
                self::assertSame([], $bindings);
                self::assertFalse($useReadPdo);
                return null;
            }
        );
        $db->expects(self::never())->method('insert');
        $this->expectException(\LogicException::class);
        $run = 'lp_'.str_repeat('a', 32);
        (new FixtureLoader($db, new TenantContext()))->load($run, $run.'_loader', $this->command());
    }

    public function test_each_writer_failure_escapes_transaction_without_success_log(): void
    {
        foreach (['audit', 'outbox'] as $failure) {
            $command = $this->command(); $context = new TenantContext(); $context->bind(17);
            $db = $this->createMock(ConnectionInterface::class); $db->method('transactionLevel')->willReturn(0);
            $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)->willReturnCallback(static fn ($operation) => $operation());
            $db->expects(self::exactly($failure === 'audit' ? 2 : 3))->method('selectOne')->willReturnCallback(static function ($sql) use ($command) {
                return str_starts_with($sql, 'INSERT')
                    ? (object) ['id' => 9, 'tenant_id' => 17, 'probe_ref' => $command->probeRef, 'correlation_id' => $command->correlationId->value]
                    : (object) ['correlation_id' => $command->correlationId->value];
            });
            $db->expects(self::exactly($failure === 'audit' ? 1 : 2))->method('insert')->willReturnCallback(static fn ($sql) => !str_contains($sql, $failure === 'audit' ? 'audit_events' : 'outbox_messages'));
            $logger = $this->createMock(LoggerInterface::class); $logger->expects(self::never())->method('info');
            try { (new RecordFoundationProofHandler($db, $context, $logger))->handle($command); self::fail('Writer failure was ignored'); }
            catch (\RuntimeException $error) { self::assertStringContainsString($failure, $error->getMessage()); }
        }
    }

    public function test_log_sink_failure_preserves_known_result_for_reconciliation(): void
    {
        $command = $this->command(); $context = new TenantContext(); $tenant = $context->bind(17);
        $known = new \Tests\Support\Foundation\ProofResult(new ProbeRecord(9, $tenant, $command->probeRef, $command->correlationId), $command->eventId);
        $db = $this->createMock(ConnectionInterface::class); $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->willReturn($known);
        $logger = $this->createMock(LoggerInterface::class); $logger->expects(self::once())->method('info')->willThrowException(new \RuntimeException('Synthetic sink failure'));
        try { (new RecordFoundationProofHandler($db, $context, $logger))->handle($command); self::fail('Sink failure returned success'); }
        catch (ProofCommittedButDiagnosticFailed $error) { self::assertSame($known, $error->result); }
    }

    public function test_nested_transaction_and_invalid_command_identifiers_are_rejected(): void
    {
        $context = new TenantContext(); $context->bind(17);
        $db = $this->createMock(ConnectionInterface::class); $db->method('transactionLevel')->willReturn(1);
        $db->expects(self::never())->method('transaction');
        try { (new RecordFoundationProofHandler($db, $context, $this->createStub(LoggerInterface::class)))->handle($this->command()); self::fail('Nested transaction accepted'); }
        catch (\LogicException) { self::assertTrue(true); }
        foreach (['raw-value', '00000000-0000-1000-8000-000000000001'] as $invalid) {
            try { new RecordFoundationProof($invalid, $this->command()->eventId, CorrelationId::mint()); self::fail('Invalid reference accepted'); }
            catch (\InvalidArgumentException) { self::assertTrue(true); }
        }
    }

    public function test_loader_validates_write_session_inside_transaction_before_catalog_or_tenant_work(): void
    {
        $context = new TenantContext();
        $began = false;
        $db = $this->createMock(ConnectionInterface::class);
        $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)
            ->willReturnCallback(static function ($operation) use (&$began) {
                $began = true;
                return $operation();
            });
        $db->expects(self::once())->method('selectOne')->willReturnCallback(
            static function ($sql, $bindings, $useReadPdo) use (&$began) {
                self::assertTrue($began);
                self::assertStringContainsString('session_user', $sql);
                self::assertFalse($useReadPdo);
                return (object) ['database' => 'synthetic_disposable', 'role' => 'fixture_loader', 'session_role' => 'other_role'];
            }
        );
        $db->expects(self::never())->method('insert');
        $this->expectExceptionMessage('Fixture connection identity differs from the qualified execution plan.');
        (new FixtureLoader($db, $context))->load('synthetic_disposable', 'fixture_loader', $this->command());
    }

    public function test_fresh_fixture_loader_creates_only_tenants_with_truthful_creation_audits_and_clears_context(): void
    {
        $context = new TenantContext(); $command = $this->command(); $selects = 0; $audits = 0;
        $db = $this->createMock(ConnectionInterface::class); $db->method('transactionLevel')->willReturn(0);
        $db->expects(self::once())->method('transaction')->with(self::isCallable(), 1)->willReturnCallback(static fn ($op) => $op());
        $db->expects(self::exactly(4))->method('selectOne')->willReturnCallback(function ($sql, $values) use (&$selects, $command) {
            ++$selects;
            if ($selects === 1) { return (object) ['database' => 'synthetic_disposable', 'role' => 'fixture_loader', 'session_role' => 'fixture_loader']; }
            if ($selects === 2) { self::assertStringContainsString("code = 'ETB' AND minor_units = 2 AND enabled = TRUE", $sql); return (object) ['code' => 'ETB', 'minor_units' => 2]; }
            self::assertStringStartsWith('INSERT INTO public.tenants', $sql);
            self::assertSame($selects === 3 ? [$command->probeRef, 'E0 synthetic tenant A'] : [$command->eventId, 'E0 synthetic tenant B'], $values);
            return (object) ['id' => $selects + 14];
        });
        $db->expects(self::exactly(2))->method('insert')->willReturnCallback(function ($sql, $values) use (&$audits, $context, $command) {
            ++$audits; self::assertSame(16 + $audits, $context->current()->value);
            self::assertStringContainsString("'e0.fixture.tenant.created'", $sql);
            self::assertStringContainsString("'SYSTEM', NULL", $sql);
            self::assertSame($values[0], $values[1]); self::assertSame($command->correlationId->value, $values[3]);
            return true;
        });
        self::assertSame(['A' => 17, 'B' => 18], (new FixtureLoader($db, $context))->load('synthetic_disposable', 'fixture_loader', $command));
        self::assertNull($context->currentOrNull());
    }
}
