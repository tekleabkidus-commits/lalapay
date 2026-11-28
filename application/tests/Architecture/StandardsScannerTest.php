<?php

declare(strict_types=1);

namespace Tests\Architecture;

use LalaPay\Standards\StandardsScanner;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class StandardsScannerTest extends TestCase
{
    #[DataProvider('negativeSources')]
    public function testSourceRuleRejectsConcreteViolation(string $rule, string $path, string $source): void
    {
        $violations = (new StandardsScanner())->inspectSource($path, $source);
        self::assertContains($rule, array_column($violations, 'rule'), json_encode($violations, JSON_PRETTY_PRINT));
        foreach ($violations as $violation) {
            self::assertSame($path, $violation['file']);
            self::assertGreaterThanOrEqual(1, $violation['line']);
            self::assertNotSame('', $violation['message']);
        }
    }

    #[DataProvider('positiveSources')]
    public function testSourceRuleRetainsLegitimateBehavior(string $path, string $source): void
    {
        self::assertSame([], (new StandardsScanner())->inspectSource($path, $source));
    }

    public function testInheritedGuardPostureDoesNotDependOnSourceFileOrder(): void
    {
        $sources = [
            'app/Modules/Deposits/Infrastructure/Eloquent/ADeposit.php' => self::code(
                'class ADeposit extends ZBase { public function fillDto(string $reference): void { $this->reference = $reference; } }'),
            'app/Modules/Deposits/Infrastructure/Eloquent/ZBase.php' => self::code(
                'abstract class ZBase extends \Illuminate\Database\Eloquent\Model { protected $guarded = ["*"]; }'),
        ];
        self::assertSame([], (new StandardsScanner())->inspectSources($sources));
        $sources['app/Modules/Deposits/Infrastructure/Eloquent/ZBase.php'] = self::code(
            'abstract class ZBase extends \Illuminate\Database\Eloquent\Model { protected $guarded = []; }');
        $violations = (new StandardsScanner())->inspectSources($sources);
        self::assertCount(2, array_filter($violations, static fn (array $v): bool => $v['rule'] === 'model-guarded'));
    }

    public function testLocalRequestAliasIsCaughtAcrossIndexedModelFiles(): void
    {
        $sources = [
            'app/Modules/Deposits/Infrastructure/Eloquent/Deposit.php' => self::code(
                'class Deposit extends \Illuminate\Database\Eloquent\Model { protected $guarded = ["*"]; }'),
            'app/Modules/Deposits/Infrastructure/Repositories/Writer.php' => self::code(
                'use Illuminate\Http\Request as Incoming; class Writer { public function run(Incoming $req, Deposit $row): void { $input = $req->all(); $copy = $input; $row->forceFill($copy); } }'),
        ];
        self::assertContains('request-all-model', array_column((new StandardsScanner())->inspectSources($sources), 'rule'));
    }

    public function testBranchTaintCannotBeErasedBySafeAlternateBranch(): void
    {
        $code = self::model(
            'public function run(\Illuminate\Http\Request $request, bool $flag): void { if ($flag) { $input = $request->all(); } else { $input = ["name" => "safe"]; } $this->fill($input); }');
        self::assertContains('request-all-model', array_column((new StandardsScanner())->inspectSource(self::modelPath(), $code), 'rule'));
    }

    public function testScanIncludesEntrypointsAndExcludesVendorTestsAndGeneratedCache(): void
    {
        $root = sys_get_temp_dir() . '/lalapay-standards-tree-' . bin2hex(random_bytes(8));
        foreach (['app', 'config', 'routes', 'bootstrap', 'public', 'tests', 'vendor', 'bootstrap/cache'] as $directory) {
            if (!is_dir($root . '/' . $directory)) {
                mkdir($root . '/' . $directory, 0700, true);
            }
        }
        $included = ['app/Probe.php', 'config/probe.php', 'routes/probe.php', 'bootstrap/app.php', 'public/index.php', 'artisan'];
        foreach ([...$included, 'tests/Probe.php', 'vendor/Probe.php', 'bootstrap/cache/config.php'] as $relative) {
            file_put_contents($root . '/' . $relative, '<?php return [];');
        }
        $violations = (new StandardsScanner())->inspectRoot($root);
        self::assertEqualsCanonicalizing($included, array_column($violations, 'file'));
        self::assertSame(['strict-types'], array_values(array_unique(array_column($violations, 'rule'))));
        // The unique Temp fixture stays outside the application; no shared path is changed.
    }

    public static function negativeSources(): iterable
    {
        yield 'DS-B3 anonymous model missing guarded posture' => ['model-guarded', self::modelPath(), self::code('$x = new class extends \\Illuminate\\Database\\Eloquent\\Model {};')];
        yield 'DS-B3 anonymous constructor raw request' => ['request-all-model', self::modelPath(), self::code('$x = new class(request()->all()) extends \\Illuminate\\Database\\Eloquent\\Model { protected $guarded = ["*"]; };')];
        yield 'DS-B17 named argument interpolation' => ['sql-literal-bindings', self::repoPath(), self::code('use Illuminate\\Support\\Facades\\DB; $id = 1; DB::select(bindings: [$id], query: "SELECT * WHERE id = {$id}");')];
        yield 'DS-B17 union nullable typed connection' => ['sql-literal-bindings', self::repoPath(), self::code('function run(\\Illuminate\\Database\\ConnectionInterface|null $db, string $sql): void { $db?->select($sql); }')];
        yield 'DS-B24 missing declaration' => ['strict-types', 'config/fixture.php', '<?php return [];'];
        yield 'DS-B24 weak declaration' => ['strict-types', 'bootstrap/app.php', '<?php declare(strict_types=0); return [];'];
        yield 'DS-B24 late declaration is not protection' => ['strict-types', 'public/index.php', '<?php $x = 1; declare(strict_types=1);'];
        yield 'DS-B24 parse failure fails scan' => ['parse-error', 'app/Support/F.php', '<?php class {'];
        yield 'DS-B3 missing explicit model posture' => ['model-guarded', self::modelPath(), self::code('class Deposit extends \Illuminate\Database\Eloquent\Model {}')];
        yield 'DS-B3 guarded empty' => ['model-guarded', self::modelPath(), self::code('use Illuminate\Database\Eloquent\Model; class Deposit extends Model { protected $guarded = []; }')];
        yield 'DS-B3 guarded partial list' => ['model-guarded', self::modelPath(), self::code('use Illuminate\Database\Eloquent\Model as Base; class Deposit extends Base { protected $guarded = ["id"]; }')];
        yield 'DS-B3 fillable defeats full guard' => ['model-fillable', self::modelPath(), self::model('protected $fillable = ["amount"];')];
        yield 'DS-B3 runtime guarded reassignment' => ['model-guard-mutation', self::modelPath(), self::model('public function unsafe(): void { $this->guarded = []; }')];
        yield 'DS-B3 runtime fillable method' => ['model-guard-mutation', self::modelPath(), self::model('public function unsafe(): void { $this->fillable(["amount"]); }')];
        yield 'DS-B3 global unguarded block' => ['model-guard-mutation', self::modelPath(), self::model('public function unsafe(): void { self::unguarded(fn () => null); }')];
        yield 'DS-B3 raw request into model static create' => ['request-all-model', self::modelPath(), self::model('public static function unsafe(\Illuminate\Http\Request $request): void { self::create($request->all()); }')];
        yield 'DS-B3 raw helper into Eloquent query create' => ['request-all-model', self::modelPath(), self::model('public static function unsafe(): void { self::query()->create(request()->all()); }')];
        yield 'DS-B3 local request alias' => ['request-all-model', self::modelPath(), self::model('public function unsafe(\Illuminate\Http\Request $req): void { $input = $req->all(); $copy = $input; $this->fill($copy); }')];
        yield 'DS-B3 unpacked request into model' => ['request-all-model', self::modelPath(), self::model('public function unsafe(\Illuminate\Http\Request $req): void { $this->forceFill([...$req->all()]); }')];
        yield 'DS-B3 constructor raw request' => ['request-all-model', self::modelPath(), self::model('public function unsafe(\Illuminate\Http\Request $req): void { $next = new Deposit($req->all()); }')];
        yield 'DS-B9 Money float parameter' => ['money-float-signature', 'app/Kernel/Shared/Money/Money.php', self::code('class Money { public function __construct(float $amount) {} }')];
        yield 'DS-B9 Rate nullable return' => ['money-float-signature', 'app/Kernel/Shared/Money/Rate.php', self::code('class Rate { public function value(): ?float { return null; } }')];
        yield 'DS-B9 Percent union parameter' => ['money-float-signature', 'app/Kernel/Shared/Money/Percent.php', self::code('class Percent { public function __construct(string|float $amount) {} }')];
        yield 'DS-B9 promoted property' => ['money-float-signature', 'app/Kernel/Shared/Money/Money.php', self::code('class Money { public function __construct(public float $amount) {} }')];
        yield 'DS-B9 union advertises money-or-float' => ['money-float-signature', 'app/Support/Bad.php', self::code('class Bad { public function amount(\App\Kernel\Shared\Money\Money|float $amount): void {} }')];
        yield 'backend02 raw facade in handler' => ['raw-sql-location', 'app/Modules/Deposits/Application/Handler.php', self::code('use Illuminate\Support\Facades\DB; DB::select("SELECT 1");')];
        yield 'backend02 grouped facade alias outside repo' => ['raw-sql-location', 'app/Modules/Deposits/Infrastructure/Adapter.php', self::code('use Illuminate\Support\Facades\{DB as Database}; Database::statement("SELECT 1");')];
        yield 'backend02 SQL in composition provider remains forbidden' => ['raw-sql-location', 'app/Providers/AppServiceProvider.php', self::code('use Illuminate\Support\Facades\DB; DB::select("SELECT 1");')];
        yield 'backend02 Support bootstrap helper SQL not sanctioned' => ['raw-sql-location', 'app/Support/Infrastructure/Database.php', self::code('use Illuminate\Database\DatabaseManager; function run(DatabaseManager $manager): void { $manager->connection()->select("SELECT 1"); }')];
        yield 'backend02 connection property SQL in handler' => ['raw-sql-location', 'app/Modules/Deposits/Application/Handler.php', self::code('use Illuminate\Database\ConnectionInterface as Connection; class Handler { public function __construct(private Connection $db) {} public function run(): void { $this->db->select("SELECT 1"); } }')];
        yield 'backend02 raw builder outside repository' => ['raw-sql-location', 'app/Modules/Deposits/Application/Handler.php', self::code('use Illuminate\Support\Facades\DB; DB::table("deposit_requests")->whereRaw("id = ?", [1])->get();')];
        yield 'DS-B17 concatenated SQL even with bindings' => ['sql-literal-bindings', self::repoPath(), self::code('use Illuminate\Support\Facades\DB; $id = 1; DB::select("SELECT * FROM deposit_requests WHERE id = " . $id, [$id]);')];
        yield 'DS-B17 interpolated SQL' => ['sql-literal-bindings', self::repoPath(), self::code('use Illuminate\Support\Facades\DB; $id = 1; DB::select("SELECT * FROM deposit_requests WHERE id = {$id}");')];
        yield 'DS-B17 constructed SQL variable' => ['sql-literal-bindings', self::repoPath(), self::code('use Illuminate\Support\Facades\DB; $sql = "SELECT " . "1"; DB::select($sql);')];
        yield 'DS-B17 injected unknown SQL parameter' => ['sql-literal-bindings', self::repoPath(), self::code('use Illuminate\Database\ConnectionInterface; function query(ConnectionInterface $db, string $sql): void { $db->select($sql); }')];
        yield 'DS-B17 fully qualified raw expression' => ['sql-literal-bindings', self::repoPath(), self::code('$column = "amount"; \Illuminate\Support\Facades\DB::raw("SUM(" . $column . ")");')];
        yield 'DS-B17 builder raw SQL concatenation' => ['sql-literal-bindings', self::repoPath(), self::code('use Illuminate\Support\Facades\DB as Database; $id = 1; Database::table("deposit_requests")->whereRaw("id = " . $id)->get();')];
        yield 'DS-B17 typed PDO prepare interpolation' => ['sql-literal-bindings', self::repoPath(), self::code('function run(\PDO $pdo, string $table): void { $pdo->prepare("SELECT * FROM {$table}"); }')];
    }

    public static function positiveSources(): iterable
    {
        yield 'DS-B3 anonymous guarded model' => [self::modelPath(), self::code('$x = new class extends \\Illuminate\\Database\\Eloquent\\Model { protected $guarded = ["*"]; };')];
        yield 'DS-B3 disabling global unguard is protective' => [self::modelPath(), self::model('public function protect(): void { self::unguard(false); }')];
        yield 'DS-B17 named argument order' => [self::repoPath(), self::code('use Illuminate\\Support\\Facades\\DB; DB::select(bindings: [1], query: "SELECT * WHERE id = ?");')];
        yield 'AST ignores comment and string pattern lookalikes' => ['app/Support/Text.php', self::code('// DB::select($unsafe); Model::unguard(); request()->all();' . "\\n" . '$label = \'DB::raw($unsafe)\';')];
        yield 'DS-B24 strict config literal' => ['config/fixture.php', self::code('return ["enabled" => false];')];
        yield 'DS-B24 artisan shebang' => ['artisan', "#!/usr/bin/env php\n<?php\ndeclare(strict_types=1);\nexit(0);\n"];
        yield 'DS-B3 explicit DTO scalar mapping' => [self::modelPath(), self::model('public function fromDto(string $ref): void { $this->public_ref = $ref; $this->save(); }')];
        yield 'DS-B3 explicit guarded and empty fillable' => [self::modelPath(), self::model('protected $fillable = [];')];
        yield 'DS-B3 validated limited model input' => [self::modelPath(), self::model('public function fromRequest(\Illuminate\Foundation\Http\FormRequest $request): void { $this->fill($request->validated()); }')];
        yield 'DS-B3 unrelated object all/create names' => ['app/Support/CollectionHelper.php', self::code('class CollectionHelper { public function all(): array { return []; } public function create(array $items): void {} public function run(): void { $this->create($this->all()); } }')];
        yield 'DS-B9 Money decimal string contract' => ['app/Kernel/Shared/Money/Money.php', self::code('final class Money { public function __construct(private readonly string $amount) {} public function toString(): string { return $this->amount; } }')];
        yield 'DS-B9 unrelated nonfinancial timing float' => ['app/Support/Timing.php', self::code('class Timing { public function seconds(): float { return 0.5; } }')];
        yield 'DS-B17 repository literal with positional bindings' => [self::repoPath(), self::code('use Illuminate\Support\Facades\DB; $id = 1; DB::select("SELECT * FROM deposit_requests WHERE id = ?", [$id]);')];
        yield 'DS-B17 repository literal with named bindings' => [self::repoPath(), self::code('use Illuminate\Support\Facades\DB; $id = 1; DB::select("SELECT * FROM deposit_requests WHERE id = :id", ["id" => $id]);')];
        yield 'DS-B17 Kernel financial transaction machinery' => ['app/Kernel/Financial/Admission.php', self::code('use Illuminate\Support\Facades\DB; DB::transaction(static function (): void { DB::statement("SELECT pg_advisory_xact_lock(?)", [1]); });')];
        yield 'DS-B17 local literal SQL variable' => [self::repoPath(), self::code('use Illuminate\Support\Facades\DB; $sql = "SELECT * FROM deposit_requests WHERE id = ?"; $copy = $sql; DB::select($copy, [1]);')];
        yield 'DS-B17 literal SQL class constant' => [self::repoPath(), self::code('use Illuminate\Support\Facades\DB; class Repository { private const SQL = "SELECT * FROM deposit_requests WHERE id = ?"; public function read(int $id): void { DB::select(self::SQL, [$id]); } }')];
        yield 'DS-B17 safe typed connection and builder' => [self::repoPath(), self::code('use Illuminate\Database\ConnectionInterface; function run(ConnectionInterface $db): void { $db->select("SELECT 1"); $db->table("deposit_requests")->whereRaw("id = ?", [1])->get(); }')];
        yield 'DS-B17 literal PDO prepare' => [self::repoPath(), self::code('function run(\PDO $pdo): void { $pdo->prepare("SELECT * FROM deposit_requests WHERE id = ?"); }')];
        yield 'backend02 manager service registration is wiring' => ['app/Providers/AppServiceProvider.php', self::code('use Illuminate\Database\DatabaseManager; use Illuminate\Foundation\Application; use Illuminate\Support\ServiceProvider; class AppServiceProvider extends ServiceProvider { public function register(): void { $this->app->singleton(DatabaseManager::class, static fn (Application $app): DatabaseManager => new DatabaseManager($app)); } }')];
        yield 'backend02 manager config is not raw SQL' => ['app/Support/Infrastructure/DatabaseBootstrap.php', self::code('use Illuminate\Database\DatabaseManager; function configure(DatabaseManager $manager): void { $manager->extend("pgsql", static fn () => null); }')];
        yield 'backend02 transaction ownership not restated' => ['app/Modules/Deposits/Application/Handler.php', self::code('use Illuminate\Support\Facades\DB; DB::transaction(static function (): void {});')];
        yield 'backend02 unrelated select method' => ['app/Support/Selector.php', self::code('class Selector { public function select(string $label): void {} public function run(): void { $this->select("label" . "only"); } }')];
    }

    private static function code(string $body): string
    {
        return "<?php\ndeclare(strict_types=1);\nnamespace Fixtures;\n" . $body . "\n";
    }

    private static function model(string $body): string
    {
        return self::code('class Deposit extends \Illuminate\Database\Eloquent\Model { protected $guarded = ["*"]; ' . $body . ' }');
    }

    private static function modelPath(): string
    {
        return 'app/Modules/Deposits/Infrastructure/Eloquent/Deposit.php';
    }

    private static function repoPath(): string
    {
        return 'app/Modules/Deposits/Infrastructure/Repositories/DepositRepository.php';
    }
}
