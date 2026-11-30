<?php

declare(strict_types=1);

namespace Tests\Feature;

use App\Kernel\Jobs\HandlesTenantJobFailure;
use App\Kernel\Jobs\PlatformJob;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Queue\CallQueuedHandler;
use Illuminate\Queue\Jobs\SyncJob;
use InvalidArgumentException;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use RuntimeException;
use Tests\TestCase;

final class TenantJobTest extends TestCase
{
    protected function setUp(): void
    {
        parent::setUp();
        JobRecorder::$handled = [];
        JobRecorder::$failure = null;
        JobRecorder::$terminalFailures = [];
    }

    private function message(PlatformJob $job): SyncJob
    {
        $payload = ['uuid' => '00000000-0000-4000-8000-000000000031', 'job' => CallQueuedHandler::class.'@call', 'data' => ['command' => serialize($job)]];
        return new SyncJob($this->app, json_encode($payload, JSON_THROW_ON_ERROR), 'disabled', 'fixture');
    }

    public function test_owned_handler_receives_scalar_identifiers_in_its_bound_unit(): void
    {
        self::assertSame('disabled', config('queue.default'));
        self::assertSame([], config('queue.connections'));
        $command = new RecordedJob(31, ['reference_id' => 'invoice-A', 'record_id' => 12]);
        self::assertSame(['tenant_id' => 31, 'schema_version' => 2, 'reference_id' => 'invoice-A', 'record_id' => 12],
            $command->__serialize());
        $message = $this->message($command);
        $message->fire();
        self::assertSame([[31, ['reference_id' => 'invoice-A', 'record_id' => 12]]], JobRecorder::$handled);
        self::assertTrue($message->isDeleted());
        self::assertNull($this->app->make(TenantContext::class)->currentOrNull());
    }

    public function test_jobs_keep_the_selected_record_when_an_owner_reuses_its_cursor(): void
    {
        $record = 12;
        $reference = 'invoice-A';
        $ids = ['record_id' => &$record, 'reference_id' => &$reference];
        $first = new RecordedJob(31, $ids);
        $record = 13;
        $reference = 'invoice-B';
        $second = new RecordedJob(31, $ids);

        $this->message($first)->fire();
        $this->message($second)->fire();
        self::assertSame([
            [31, ['record_id' => 12, 'reference_id' => 'invoice-A']],
            [31, ['record_id' => 13, 'reference_id' => 'invoice-B']],
        ], JobRecorder::$handled);
        self::assertNull($this->app->make(TenantContext::class)->currentOrNull());
    }

    public function test_reconstructed_job_owns_its_validated_scalar_values(): void
    {
        $id = 12;
        $wire = ['tenant_id' => 31, 'schema_version' => 2, 'reference_id' => 'invoice-A', 'record_id' => &$id];
        $job = (new \ReflectionClass(RecordedJob::class))->newInstanceWithoutConstructor();
        $job->__unserialize($wire);
        $id = 13;
        self::assertSame(12, $job->__serialize()['record_id']);
    }

    public function test_exception_clears_scope_and_next_legitimate_command_can_run(): void
    {
        $context = $this->app->make(TenantContext::class);
        $failure = JobRecorder::$failure = new RuntimeException('Fixture handler interrupted.');
        $first = $this->message(new RecordedJob(31, ['reference_id' => 'invoice-A', 'record_id' => 12]));
        try {
            $first->fire();
            self::fail('Expected handler failure.');
        } catch (RuntimeException $caught) {
            self::assertSame($failure, $caught);
        }
        self::assertFalse($first->isDeleted());
        self::assertNull($context->currentOrNull());
        JobRecorder::$failure = null;
        $next = $this->message(new RecordedJob(47, ['reference_id' => 'invoice-B', 'record_id' => 22]));
        $next->fire();
        self::assertSame([31, 47], array_column(JobRecorder::$handled, 0));
        self::assertNull($context->currentOrNull());
    }

    public function test_existing_unit_must_finish_before_a_job_can_start(): void
    {
        $context = $this->app->make(TenantContext::class);
        $owner = $context->bind(31);
        $message = $this->message(new RecordedJob(31, ['reference_id' => 'invoice-A', 'record_id' => 12]));
        try {
            $message->fire();
            self::fail('Expected an overlapping unit to be rejected.');
        } catch (LogicException) {
            self::assertSame($owner, $context->current());
            self::assertSame([], JobRecorder::$handled);
            self::assertFalse($message->isDeleted());
        } finally {
            $context->clear();
        }
    }

    public function test_reconstructed_terminal_callbacks_receive_their_own_tenant_and_optional_cause(): void
    {
        $context = $this->app->make(TenantContext::class);
        $message = $this->message(new FailureAwareJob(31, ['record_id' => 12]));
        try {
            $message->fire();
            self::fail('Expected fixture handler failure.');
        } catch (RuntimeException $cause) {
            self::assertSame('Synthetic handler failure.', $cause->getMessage());
        }
        self::assertNull($context->currentOrNull());
        $message->fail($cause);
        self::assertNull($context->currentOrNull());
        $this->message(new FailureAwareJob(47, ['record_id' => 22]))->fail();
        self::assertSame([[31, 12, $cause], [47, 22, null]], JobRecorder::$terminalFailures);
        self::assertNull($context->currentOrNull());
    }

    public function test_throwing_terminal_callback_releases_its_execution_unit(): void
    {
        $error = JobRecorder::$failure = new RuntimeException('Synthetic cleanup failure.');
        try {
            $this->message(new FailureAwareJob(31, ['record_id' => 12]))->fail();
            self::fail('Expected the callback exception.');
        } catch (RuntimeException $caught) {
            self::assertSame($error, $caught);
        }
        self::assertNull($this->app->make(TenantContext::class)->currentOrNull());
    }

    public function test_terminal_callback_preserves_an_existing_unit_even_for_the_same_tenant(): void
    {
        $context = $this->app->make(TenantContext::class);
        $owner = $context->bind(31);
        try {
            $this->message(new FailureAwareJob(31, ['record_id' => 12]))->fail();
            self::fail('Expected overlapping callback rejection.');
        } catch (LogicException) {
            self::assertSame($owner, $context->current());
            self::assertSame([], JobRecorder::$terminalFailures);
            // A job without a terminal callback does not start another unit.
            $this->message(new RecordedJob(31, ['record_id' => 12, 'reference_id' => 'invoice-A']))->fail();
            self::assertSame($owner, $context->current());
        } finally {
            $context->clear();
        }
    }

    public function test_invalid_owner_declarations_cannot_emit_an_envelope(): void
    {
        foreach ([
            [UnversionedJob::class, []], [NumericFieldJob::class, [0 => 12]],
            [EmptyFieldJob::class, ['' => 12]], [ReservedFieldJob::class, ['tenant_id' => 31]],
        ] as [$job, $ids]) {
            try {
                new $job(31, $ids);
                self::fail('Expected invalid owner declaration.');
            } catch (InvalidArgumentException) {
                self::assertSame([], JobRecorder::$handled);
            }
        }
    }

    /** @return iterable<string, array{array<string,mixed>}> */
    public static function invalidPayloads(): iterable
    {
        $valid = ['tenant_id' => 31, 'schema_version' => 2, 'reference_id' => 'invoice-A', 'record_id' => 12];
        foreach (['tenant_id', 'schema_version', 'reference_id', 'record_id'] as $field) {
            $missing = $valid;
            unset($missing[$field]);
            yield 'missing '.$field => [$missing];
        }
        yield 'numeric text tenant' => [array_replace($valid, ['tenant_id' => '31'])];
        yield 'unassigned tenant' => [array_replace($valid, ['tenant_id' => 0])];
        yield 'unrecognized schema' => [array_replace($valid, ['schema_version' => 3])];
        yield 'extra field' => [$valid + ['extra_id' => 3]];
        yield 'wrong identifier type' => [array_replace($valid, ['record_id' => '12'])];
        yield 'non-scalar identifier' => [array_replace($valid, ['record_id' => new \stdClass()])];
    }

    /** @param array<string,mixed> $wire */
    #[DataProvider('invalidPayloads')]
    public function test_invalid_wire_shape_is_rejected_before_any_binding(array $wire): void
    {
        $job = (new \ReflectionClass(RecordedJob::class))->newInstanceWithoutConstructor();
        try {
            $job->__unserialize($wire);
            self::fail('Expected invalid job envelope.');
        } catch (InvalidArgumentException) {
            self::assertNull($this->app->make(TenantContext::class)->currentOrNull());
            self::assertSame([], JobRecorder::$handled);
        }
    }
}

final class JobRecorder
{
    public static array $handled = [];
    public static array $terminalFailures = [];
    public static ?RuntimeException $failure = null;
}

final readonly class RecordedJob extends PlatformJob
{
    protected const int SCHEMA_VERSION = 2;
    protected const array IDENTIFIER_TYPES = ['reference_id' => 'string', 'record_id' => 'int'];

    public function handle(TenantContext $context): void
    {
        JobRecorder::$handled[] = [$context->current()->value, $this->identifiers];
        if (JobRecorder::$failure !== null) { throw JobRecorder::$failure; }
    }
}


final readonly class FailureAwareJob extends PlatformJob implements HandlesTenantJobFailure
{
    protected const int SCHEMA_VERSION = 1;
    protected const array IDENTIFIER_TYPES = ['record_id' => 'int'];

    public function handle(): never
    {
        throw new RuntimeException('Synthetic handler failure.');
    }

    public function handleTenantFailure(?\Throwable $exception): void
    {
        JobRecorder::$terminalFailures[] = [app(TenantContext::class)->current()->value,
            $this->identifiers['record_id'], $exception];
        if (JobRecorder::$failure !== null) { throw JobRecorder::$failure; }
    }
}

final readonly class UnversionedJob extends PlatformJob {}
final readonly class NumericFieldJob extends PlatformJob
{
    protected const int SCHEMA_VERSION = 1;
    protected const array IDENTIFIER_TYPES = ['int'];
}
final readonly class EmptyFieldJob extends PlatformJob
{
    protected const int SCHEMA_VERSION = 1;
    protected const array IDENTIFIER_TYPES = ['' => 'int'];
}
final readonly class ReservedFieldJob extends PlatformJob
{
    protected const int SCHEMA_VERSION = 1;
    protected const array IDENTIFIER_TYPES = ['tenant_id' => 'int'];
}
