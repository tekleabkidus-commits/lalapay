<?php
declare(strict_types=1);
use App\Kernel\Jobs\HandlesTenantJobFailure;
use App\Kernel\Jobs\PlatformJob;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Queue\CallQueuedHandler;
use Illuminate\Queue\Events\JobFailed;
use Illuminate\Queue\Jobs\SyncJob;
use Tests\TestCase;
final class Observations { public static array $records = []; }
final readonly class FailureProbe extends PlatformJob implements HandlesTenantJobFailure {
    protected const int SCHEMA_VERSION = 2;
    public function handleTenantFailure(?Throwable $e): void {
        Observations::$records[] = [app(TenantContext::class)->current()->value, $e?->getMessage()];
    }
}
final class IndependentFailureBoundaryTest extends TestCase {
    public function test_next_terminal_callback_and_laravel_failure_event_get_their_own_context(): void {
        $events = [];
        $this->app['events']->listen(JobFailed::class, function (JobFailed $event) use (&$events) {
            $events[] = [$this->app->make(TenantContext::class)->currentOrNull(),$event->job->hasFailed()];
        });
        foreach ([31, 47] as $id) {
            $payload=['job'=>CallQueuedHandler::class.'@call','data'=>['command'=>serialize(new FailureProbe($id))]];
            $message=new SyncJob($this->app,json_encode($payload, JSON_THROW_ON_ERROR),'disabled','fixture');
            $message->fail($id===31?new Exception('terminal'):null);
            self::assertTrue($message->isDeleted());
        }
        self::assertSame([[31,'terminal'],[47,null]],Observations::$records);
        self::assertSame([[null,true],[null,true]],$events);
    }
}
