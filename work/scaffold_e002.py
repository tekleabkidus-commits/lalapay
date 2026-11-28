"""Create the approved E0 modular foundation; no financial behavior or default auth schema."""
from pathlib import Path
import json, re, shutil

ROOT=Path(__file__).resolve().parents[1]
APP=ROOT/'application'
SOURCE=ROOT/'work/framework-13.10.1'
def put(name, text):
    path=APP/name
    if path.exists():
        raise RuntimeError('Refuse to overwrite: '+str(path))
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text.strip()+'\n',encoding='utf-8')
def php(name, body):
    put(name,'<?php\n\ndeclare(strict_types=1);\n\n'+body.strip())

composer={
 'name':'lalapay/application','type':'project','license':'proprietary',
 'description':'LalaPay modular foundation pinned to source documentation 2.1.0',
 'require':{'php':'^8.3','ext-bcmath':'*','ext-curl':'*','ext-intl':'*','ext-mbstring':'*','ext-openssl':'*','ext-pdo_pgsql':'*','laravel/framework':'^13.17'},
 'require-dev':{'phpunit/phpunit':'^12.5.12','mockery/mockery':'^1.6','phpstan/phpstan':'^2.1','nikic/php-parser':'^5.6'},
 'autoload':{'psr-4':{'App\\':'app/'}},
 'autoload-dev':{'psr-4':{'Tests\\':'tests/','LalaPay\\Architecture\\':'tools/architecture/'}},
 'scripts':{'test':'@php vendor/phpunit/phpunit','analyse':'@php vendor/phpstan/phpstan/phpstan analyse --memory-limit=1G','architecture':'@php tools/architecture/check.php'},
 'config':{'sort-packages':True,'allow-plugins':False,'platform':{'php':'8.3.30'}},
 'minimum-stability':'stable','prefer-stable':True,
 'extra':{'laravel':{'dont-discover':['*']}}
}
put('composer.json',json.dumps(composer,indent=4))
for name in ['artisan','public/index.php']:
    text=(SOURCE/name).read_text()
    text=text.replace('<?php','<?php\n\ndeclare(strict_types=1);',1)
    put(name,text)
put('.gitignore','/vendor/\n/node_modules/\n/.env\n/.env.*\n!/.env.example\n/bootstrap/cache/*.php\n/storage/*\n!/storage/.gitkeep\n/.phpunit.cache/\n/.phpstan-cache/')
put('storage/.gitkeep','')
for name in ['bootstrap/cache','storage/framework/cache/data','storage/framework/sessions','storage/framework/views','storage/logs','database/migrations','database/factories','database/seeders']:
    (APP/name).mkdir(parents=True,exist_ok=True)

modules=re.findall(r'^\| \*\*(\w+)\*\* \|', (ROOT/'documentation/docs-engineering/backend/01-BACKEND-ARCHITECTURE.md').read_text(),re.M)
assert len(modules)==30
modules+=['FeatureToggles','FundingRequests','ReconciliationFeed','FloatControl','ProviderReversals','Limits']
put('architecture/modules.json',json.dumps({'source':'backend/01 §4 + backend/02 CHG-0005; 2.1.0','modules':modules,'disputed_graph_nodes':['SupportLookup'],'disputed_edges':['ProviderReversals->Deposits','ProviderReversals->Withdrawals','ProviderReversals->Fraud']},indent=2))
dirs=['Http/Controllers','Http/Requests','Http/Resources','Http/Routes','Application/Commands','Application/Queries','Application/Handlers','Application/DTOs','Domain/Models','Domain/ValueObjects','Domain/Events','Domain/Rules','Infrastructure/Eloquent','Infrastructure/Repositories','Infrastructure/Adapters','Infrastructure/Jobs']
for module in modules:
    for name in dirs:
        put(f'app/Modules/{module}/{name}/.gitkeep','')
    put(f'app/Modules/{module}/README.md',f'# {module}\n\nCanonical module skeleton only. Empty layers are reserved; no business behavior, permission or financial authority is implemented by folder presence. See architecture/modules.json and the frozen owner documents.')
    php(f'app/Modules/{module}/Providers/{module}ServiceProvider.php',f'''namespace App\\Modules\\{module}\\Providers;

use App\\Support\\ModuleServiceProvider;

final class {module}ServiceProvider extends ModuleServiceProvider
{{
    protected string $module = '{module}';
}}''')
php('bootstrap/providers.php','return [\n    App\\Providers\\AppServiceProvider::class,\n'+''.join(f'    App\\Modules\\{m}\\Providers\\{m}ServiceProvider::class,\n' for m in modules)+'];')
php('app/Support/ModuleServiceProvider.php',r'''namespace App\Support;

use Illuminate\Support\ServiceProvider;

abstract class ModuleServiceProvider extends ServiceProvider
{
    protected string $module;

    public function boot(): void
    {
        if ($this->app->routesAreCached()) {
            return;
        }
        foreach (['agent','backoffice','saas','iframe','provider','internal'] as $surface) {
            $path = app_path("Modules/{$this->module}/Http/Routes/{$surface}.php");
            if (is_file($path)) {
                $register = require base_path("routes/{$surface}.php");
                $register($path);
            }
        }
    }
}''')
for surface,guard in [('agent','auth:agent'),('backoffice','auth:tenant_user'),('saas','auth:saas_user'),('iframe','session-token'),('provider','credential-signature'),('internal','network-ops')]:
    php(f'routes/{surface}.php',f'''use Illuminate\\Support\\Facades\\Route;

// Owning guard: {guard}; business surfaces remain denied until their E1/E9/E10 contract lands.
return static function (string $moduleRoutes): void {{
    Route::prefix('{surface}')->middleware(['correlation', '{'internal-access' if surface=='internal' else 'surface-disabled'}'])->group($moduleRoutes);
}};''')
for name in ['Kernel/Shared/Money','Kernel/Tenancy','Kernel/Events','Kernel/Financial','Kernel/Errors']:
    put('app/'+name+'/.gitkeep','')
php('app/Kernel/Clock/Clock.php',r'''namespace App\Kernel\Clock;

interface Clock
{
    public function now(): \DateTimeImmutable;
}''')
php('app/Kernel/Clock/SystemClock.php',r'''namespace App\Kernel\Clock;

final class SystemClock implements Clock
{
    public function now(): \DateTimeImmutable
    {
        return new \DateTimeImmutable('now', new \DateTimeZone('UTC'));
    }
}''')
php('app/Modules/SystemHealth/Application/DTOs/HealthSummary.php',r'''namespace App\Modules\SystemHealth\Application\DTOs;

final readonly class HealthSummary
{
    public function __construct(public string $status, public string $observedAt) {}
}''')
php('app/Modules/SystemHealth/Application/Queries/HealthQuery.php',r'''namespace App\Modules\SystemHealth\Application\Queries;

final readonly class HealthQuery {}''')
php('app/Modules/SystemHealth/Application/Handlers/HealthQueryHandler.php',r'''namespace App\Modules\SystemHealth\Application\Handlers;

use App\Kernel\Clock\Clock;
use App\Modules\SystemHealth\Application\DTOs\HealthSummary;
use App\Modules\SystemHealth\Application\Queries\HealthQuery;

final readonly class HealthQueryHandler
{
    public function __construct(private Clock $clock) {}

    public function handle(HealthQuery $query): HealthSummary
    {
        return new HealthSummary('booted', $this->clock->now()->format(DATE_ATOM));
    }
}''')
php('app/Modules/SystemHealth/Domain/Rules/HealthPolicy.php',r'''namespace App\Modules\SystemHealth\Domain\Rules;

use Illuminate\Contracts\Auth\Authenticatable;
use Illuminate\Http\Request;

final readonly class HealthPolicy
{
    public function __construct(private Request $request) {}

    public function view(?Authenticatable $user = null): bool
    {
        return $this->request->attributes->get('ops_authorized') === true;
    }
}''')
php('app/Modules/SystemHealth/Http/Requests/HealthRequest.php',r'''namespace App\Modules\SystemHealth\Http\Requests;

use Illuminate\Foundation\Http\FormRequest;
use Illuminate\Support\Facades\Gate;

final class HealthRequest extends FormRequest
{
    public function authorize(): bool { return Gate::allows('view-system-health'); }

    /** @return array<string, list<string>> */
    public function rules(): array { return ['probe' => ['sometimes', 'in:boot']]; }
}''')
php('app/Modules/SystemHealth/Http/Controllers/HealthController.php',r'''namespace App\Modules\SystemHealth\Http\Controllers;

use App\Modules\SystemHealth\Application\Handlers\HealthQueryHandler;
use App\Modules\SystemHealth\Application\Queries\HealthQuery;
use App\Modules\SystemHealth\Http\Requests\HealthRequest;
use Illuminate\Http\JsonResponse;

final class HealthController
{
    public function __invoke(HealthRequest $request, HealthQueryHandler $handler): JsonResponse
    {
        $request->validated();
        $result = $handler->handle(new HealthQuery());
        return new JsonResponse(['status' => $result->status, 'observed_at' => $result->observedAt]);
    }
}''')
php('app/Modules/SystemHealth/Http/Routes/internal.php',r'''use App\Modules\SystemHealth\Http\Controllers\HealthController;
use Illuminate\Support\Facades\Route;

Route::get('/health', HealthController::class)->name('internal.health');''')
php('app/Providers/AppServiceProvider.php',r'''namespace App\Providers;

use App\Kernel\Clock\Clock;
use App\Kernel\Clock\SystemClock;
use App\Modules\SystemHealth\Domain\Rules\HealthPolicy;
use Illuminate\Support\Facades\Gate;
use Illuminate\Support\ServiceProvider;

final class AppServiceProvider extends ServiceProvider
{
    public function register(): void { $this->app->bind(Clock::class, SystemClock::class); }
    public function boot(): void { Gate::define('view-system-health', [HealthPolicy::class, 'view']); }
}''')
php('app/Support/SurfaceDisabled.php',r'''namespace App\Support;

use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

final class SurfaceDisabled
{
    public function handle(Request $request, Closure $next): Response
    {
        abort(503);
    }
}''')
php('app/Support/InternalAccess.php',r'''namespace App\Support;

use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

// E0.03 supplies the actual environment secret/network adapter. Until then deny.
final class InternalAccess
{
    public function handle(Request $request, Closure $next): Response { abort(403); }
}''')
php('app/Kernel/Correlation/CorrelationMiddleware.php',r'''namespace App\Kernel\Correlation;

use Closure;
use Illuminate\Http\Request;
use Illuminate\Support\Str;
use Symfony\Component\HttpFoundation\Response;

final class CorrelationMiddleware
{
    public function handle(Request $request, Closure $next): Response
    {
        $incoming = $request->header('X-Correlation-Id');
        $id = is_string($incoming) && preg_match('/\A[a-zA-Z0-9_-]{16,64}\z/D', $incoming) === 1 ? $incoming : (string) Str::uuid();
        $request->attributes->set('correlation_id', $id);
        $response = $next($request);
        $response->headers->set('X-Correlation-Id', $id);
        return $response;
    }
}''')
php('bootstrap/app.php',r'''use Illuminate\Foundation\Application;
use Illuminate\Foundation\Configuration\Exceptions;
use Illuminate\Foundation\Configuration\Middleware;
use Illuminate\Http\Request;

return Application::configure(basePath: dirname(__DIR__))
    ->withRouting(using: static function (): void {})
    ->withMiddleware(static function (Middleware $middleware): void {
        $middleware->alias([
            'correlation' => App\Kernel\Correlation\CorrelationMiddleware::class,
            'internal-access' => App\Support\InternalAccess::class,
            'surface-disabled' => App\Support\SurfaceDisabled::class,
        ]);
    })
    ->withExceptions(static function (Exceptions $exceptions): void {
        $exceptions->shouldRenderJsonWhen(static fn (Request $request): bool => true);
    })->create();''')
php('config/app.php',r'''return [
    'name' => 'LalaPay', 'env' => env('APP_ENV','local'), 'debug' => false,
    'url' => env('APP_URL','http://localhost'), 'timezone' => 'UTC',
    'locale' => 'en', 'fallback_locale' => 'en',
    'cipher' => 'AES-256-CBC', 'key' => null, 'previous_keys' => [],
    'maintenance' => ['driver' => 'file'],
];''')
php('config/logging.php',r'''return ['default' => 'stderr', 'channels' => [
    'stderr' => ['driver' => 'monolog', 'handler' => Monolog\Handler\StreamHandler::class,
        'with' => ['stream' => 'php://stderr'], 'level' => 'warning'],
]];''')
php('config/cache.php',"return ['default'=>'array','stores'=>['array'=>['driver'=>'array','serialize'=>false]],'prefix'=>'lalapay'];")
php('config/session.php',"return ['driver'=>'array','lifetime'=>1,'encrypt'=>false,'cookie'=>'lalapay','path'=>'/','domain'=>null,'secure'=>true,'http_only'=>true,'same_site'=>'strict'];")
php('config/auth.php',"return ['defaults'=>['guard'=>'web'], 'guards'=>['web'=>['driver'=>'session','provider'=>'none']], 'providers'=>[]];")
put('.env.example','APP_ENV=local\nAPP_URL=http://localhost\n# E0.03 defines reference-only secret configuration; never put credentials here.')
put('phpstan.neon','parameters:\n    level: 8\n    paths:\n        - app/Kernel/Clock\n        - app/Modules/SystemHealth/Application\n    tmpDir: .phpstan-cache\n# Broaden only with explicit framework type support; architecture checker covers all application PHP.')
put('phpunit.xml','''<?xml version="1.0" encoding="UTF-8"?>
<phpunit bootstrap="vendor/autoload.php" cacheDirectory=".phpunit.cache" colors="true">
  <testsuites><testsuite name="foundation"><directory>tests/Unit</directory><directory>tests/Feature</directory><directory>tests/Architecture</directory></testsuite></testsuites>
  <php><env name="APP_ENV" value="ci"/><env name="APP_DEBUG" value="false"/></php>
</phpunit>''')
for directory in ['Unit','Feature','Integration','Concurrency','Property','Security','Contract','Architecture']:
    (APP/'tests'/directory).mkdir(parents=True,exist_ok=True)
php('tests/TestCase.php',r'''namespace Tests;

abstract class TestCase extends \Illuminate\Foundation\Testing\TestCase {}''')
php('tests/Feature/FoundationBootTest.php',r'''namespace Tests\Feature;

use App\Kernel\Clock\Clock;
use App\Modules\SystemHealth\Application\Handlers\HealthQueryHandler;
use App\Modules\SystemHealth\Application\Queries\HealthQuery;
use Tests\TestCase;

final class FoundationBootTest extends TestCase
{
    public function test_E002_AC05_health_query_resolves_lower_clock_contract(): void
    {
        $this->assertInstanceOf(Clock::class, $this->app->make(Clock::class));
        $summary = $this->app->make(HealthQueryHandler::class)->handle(new HealthQuery());
        $this->assertSame('booted', $summary->status);
        $this->assertStringEndsWith('+00:00', $summary->observedAt);
    }

    public function test_internal_health_denies_access_before_ops_credentials_exist(): void
    {
        $this->getJson('/internal/health')->assertForbidden();
    }
}''')
put('README.md','''# LalaPay application foundation

Source authority is the sibling documentation/ release 2.1.0, verified through tooling/baseline/. The active progress record is ../claude-codex-stage-kit-1.0.1/engineering/E00/SESSION-HANDOFF.md; folder presence does not imply domain implementation.

Install with `composer install --no-scripts --no-plugins`. Run `composer test`, `composer architecture` and `composer analyse`. No automatic key generation, database migration, asset publishing or postinstall scripts are configured. The clean upstream Laravel skeleton was used only for artisan/public boot files; no rejected demo input is used.

All 36 canonical modules have explicit empty layers. Business HTTP surfaces and unconfigured internal access are denied. No tenant, payment, ledger, provider, scheduler, UI or queue publisher is implemented by this scaffold. Hosting capability verification and named human code owners remain pending.
''')
print('Created modular foundation from approved source inventory:',len(modules),'modules.')
