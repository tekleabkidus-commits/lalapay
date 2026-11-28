<?php

declare(strict_types=1);

namespace Tests\Architecture;

use LalaPay\Architecture\ArchitectureScanner;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

require_once dirname(__DIR__, 2) . '/tools/architecture/ArchitectureScanner.php';

/**
 * Source-only architecture fixtures: no database, network, application boot, or mutation.
 * Negative fixtures assert the intended rule; overlapping violations are permitted.
 */
final class ArchitectureScannerTest extends TestCase
{
    #[DataProvider('forbiddenSources')]
    public function test_forbidden_source_emits_expected_rule(
        string $rule,
        string $relativePath,
        string $source,
    ): void {
        $violations = $this->scanner()->inspectSource($relativePath, $source);

        self::assertContains(
            $rule,
            array_column($violations, 'rule'),
            'Expected ' . $rule . ': ' . json_encode($violations, JSON_PRETTY_PRINT),
        );
        $this->assertDiagnosticShape($relativePath, $violations);
    }

    #[DataProvider('allowedSources')]
    public function test_allowed_source_has_no_diagnostics(string $relativePath, string $source): void
    {
        self::assertSame([], $this->scanner()->inspectSource($relativePath, $source));
    }

    public function test_parse_errors_are_actionable_diagnostics(): void
    {
        $relativePath = 'app/Modules/Deposits/Application/Broken.php';
        $violations = $this->scanner()->inspectSource($relativePath, '<?php class Broken {');

        self::assertContains('parse-error', array_column($violations, 'rule'));
        $this->assertDiagnosticShape($relativePath, $violations);
    }

    public function test_environment_helper_is_allowed_in_config(): void
    {
        self::assertSame([], $this->scanner()->inspectSource(
            'config/foundation.php',
            "<?php declare(strict_types=1); return ['plane' => env('APP_ENV', 'local')];",
        ));
    }

    public function test_decimal_arithmetic_is_allowed_only_in_canonical_money_kernel(): void
    {
        self::assertSame([], $this->scanner()->inspectSource(
            'app/Kernel/Shared/Money/Money.php',
            self::source('App\\Kernel\\Shared\\Money', '', "\$x = bcadd('1.00', '2.00', 2);"),
        ));
    }

    public function test_old_money_kernel_location_is_rejected(): void
    {
        $relativePath = 'app/Kernel/Money/Money.php';
        $violations = $this->scanner()->inspectSource(
            $relativePath,
            self::source('App\\Kernel\\Money', '', "\$x = bcadd('1.00', '2.00', 2);"),
        );

        self::assertContains('decimal-location', array_column($violations, 'rule'));
        $this->assertDiagnosticShape($relativePath, $violations);
    }

    public function test_comments_and_strings_do_not_trigger_code_rules(): void
    {
        self::assertSame([], $this->scanner()->inspectSource(
            'app/Modules/Deposits/Application/Fixture.php',
            self::source('App\\Modules\\Deposits\\Application', '', <<<'PHP'
                // DB::transaction(fn () => Http::get('example')); env('APP_ENV'); bcadd('1', '2');
                $example = "DB::table('agent_float_ledger_entries')->insert([]);";
                PHP),
        ));
    }

    public function test_root_scan_covers_application_config_and_routes_but_excludes_fixtures_and_vendor(): void
    {
        $root = sys_get_temp_dir() . '/lalapay-architecture-fixture-' . bin2hex(random_bytes(12));
        $directories = ['app', 'app/Modules', 'app/Modules/Deposits', 'app/Modules/Deposits/Application', 'config', 'routes', 'tests', 'vendor'];
        $files = [
            'app/Modules/Deposits/Application/Fixture.php' => self::source(
                'App\\Modules\\Deposits\\Application',
                '',
                "\$x = env('APP_ENV');",
            ),
            'config/foundation.php' => "<?php return ['plane' => env('APP_ENV')];",
            'routes/agent.php' => "<?php \$x = env('APP_ENV');",
            'tests/Excluded.php' => '<?php class Broken {',
            'vendor/Excluded.php' => '<?php class Broken {',
        ];

        self::assertTrue(mkdir($root, 0700));

        try {
            foreach ($directories as $directory) {
                self::assertTrue(mkdir($root . '/' . $directory, 0700));
            }
            foreach ($files as $path => $source) {
                self::assertNotFalse(file_put_contents($root . '/' . $path, $source));
            }

            $violations = $this->scanner()->inspectRoot($root);
            $paths = array_values(array_unique(array_column($violations, 'file')));
            sort($paths);

            self::assertSame([
                'app/Modules/Deposits/Application/Fixture.php',
                'routes/agent.php',
            ], $paths);
            self::assertSame(['env-location'], array_values(array_unique(array_column($violations, 'rule'))));
        } finally {
            // Delete only exact paths created above beneath this unique test-owned root.
            foreach (array_keys($files) as $path) {
                if (is_file($root . '/' . $path)) {
                    unlink($root . '/' . $path);
                }
            }
            foreach (array_reverse($directories) as $directory) {
                if (is_dir($root . '/' . $directory)) {
                    rmdir($root . '/' . $directory);
                }
            }
            rmdir($root);
        }
    }

    public static function forbiddenSources(): iterable
    {
        yield 'provider creditPlayer transport inside transaction is forbidden' => [
            'transaction-side-effect',
            'app/Modules/Deposits/Application/Fixture.php',
            <<<'PHP'
            <?php
            declare(strict_types=1);
            namespace App\Modules\Deposits\Application;
            use App\Modules\ProviderIntegrations\Application\Contracts\ProviderAdapter;
            use Illuminate\Support\Facades\DB;
            final class Fixture
            {
                public function run(ProviderAdapter $provider): void
                {
                    DB::transaction(static function () use ($provider): void {
                        $provider->creditPlayer('transaction-reference', '100.00');
                    });
                }
            }
            PHP,
        ];

        yield 'Kernel Support cannot depend on module contract' => [
            'module-edge',
            'app/Kernel/Support/Fixture.php',
            self::source(
                'App\\Kernel\\Support',
                'use App\\Modules\\SystemHealth\\Application\\Contracts\\HealthReader;',
                '$x = HealthReader::class;',
            ),
        ];

        yield 'Reporting cannot mutate routing exposures' => ['read-side-financial-write', ...self::moduleSource('Reporting/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'routing_exposures\')->update([\'id\' => 1]);')];
        yield 'FloatControl cannot mutate float holds' => ['read-side-financial-write', ...self::moduleSource('FloatControl/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'float_holds\')->delete();')];
        yield 'ReconciliationFeed cannot mutate funding requests' => ['read-side-financial-write', ...self::moduleSource('ReconciliationFeed/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'float_funding_requests\')->insert([\'id\' => 1]);')];
        yield 'feature catalog cannot be queried outside owner' => ['feature-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'feature_catalog\')->first();')];
        yield 'platform feature boundaries cannot be queried outside owner' => ['feature-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'platform_feature_boundaries\')->first();')];
        yield 'agent feature allowances cannot be queried outside owner' => ['feature-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'agent_feature_allowances\')->first();')];
        yield 'dynamic raw SQL fails closed' => ['foreign-table', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', '$sql = runtime_query(); DB::statement($sql);')];
        yield 'observer unknown receiver write fails closed' => ['observer-write', ...self::moduleSource('Deposits/Infrastructure/Observers', '', '$entity = runtime_entity(); $entity->save();')];
        yield 'queued listener unknown receiver write fails closed' => ['listener-write', ...self::moduleSource('Deposits/Application/Listeners', 'use Illuminate\\Contracts\\Queue\\ShouldQueue;', '$entity = runtime_entity(); $entity->update([\'id\' => 1]);', 'ShouldQueue')];
        yield 'controller injected Guzzle client performs IO' => [
            'controller-io',
            'app/Modules/Deposits/Http/Controllers/Fixture.php',
            <<<'PHP'
            <?php
            declare(strict_types=1);
            namespace App\Modules\Deposits\Http\Controllers;
            use GuzzleHttp\ClientInterface as ProviderClient;
            final class Fixture
            {
                public function run(ProviderClient $client): void
                {
                    $client->request('POST', 'https://provider.invalid/charge');
                }
            }
            PHP,
        ];
        yield 'controller injected PSR HTTP client performs IO' => [
            'controller-io',
            'app/Modules/Deposits/Http/Controllers/Fixture.php',
            <<<'PHP'
            <?php
            declare(strict_types=1);
            namespace App\Modules\Deposits\Http\Controllers;
            use Psr\Http\Client\ClientInterface as ProviderClient;
            use Psr\Http\Message\RequestInterface;
            final class Fixture
            {
                public function run(ProviderClient $client, RequestInterface $request): void
                {
                    $client->sendRequest($request);
                }
            }
            PHP,
        ];
        yield 'transaction captures injected Guzzle client' => [
            'transaction-side-effect',
            'app/Modules/Deposits/Application/Fixture.php',
            <<<'PHP'
            <?php
            declare(strict_types=1);
            namespace App\Modules\Deposits\Application;
            use GuzzleHttp\ClientInterface as ProviderClient;
            use Illuminate\Support\Facades\DB;
            final class Fixture
            {
                public function run(ProviderClient $client): void
                {
                    DB::transaction(static function () use ($client): void {
                        $client->request('POST', 'https://provider.invalid/charge');
                    });
                }
            }
            PHP,
        ];

        yield 'Reporting cannot read arbitrary foreign financial source' => ['foreign-table', ...self::moduleSource('Reporting/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->first();')];
        yield 'Reconciliation cannot read arbitrary foreign financial source' => ['foreign-table', ...self::moduleSource('Reconciliation/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'withdrawal_requests\')->first();')];
        yield 'assigned database builder keeps ledger ownership' => ['ledger-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', '$builder = DB::table(\'agent_float_ledger_entries\'); $builder->insert([\'id\' => 1]);')];
        yield 'SQL statement cannot bypass ledger ownership' => ['ledger-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::statement(\'INSERT INTO agent_float_ledger_entries (id) VALUES (1)\');')];
        yield 'env function import alias outside config' => ['env-location', ...self::moduleSource('Deposits/Application', 'use function env as environment;', '$x = environment(\'APP_ENV\');')];
        yield 'decimal function import alias outside money kernel' => ['decimal-location', ...self::moduleSource('Deposits/Domain', 'use function bcadd as decimal_add;', '$x = decimal_add(\'1.00\', \'2.00\', 2);')];
        yield 'Pennant check outside FeatureToggles owner' => ['feature-owner', ...self::moduleSource('Deposits/Application', 'use Laravel\\Pennant\\Feature;', '$x = Feature::active(\'deposits\');')];
        yield 'aliased Pennant check outside FeatureToggles owner' => ['feature-owner', ...self::moduleSource('Deposits/Application', 'use Laravel\\Pennant\\Feature as Flags;', '$x = Flags::active(\'deposits\');')];
        yield 'unknown module is rejected' => ['module-inventory', ...self::moduleSource('SupportLookup/Application', '', '$x = 1;', '', '')];
        yield 'upward module edge through contract' => ['module-edge', ...self::moduleSource('Agents/Application', 'use App\\Modules\\Deposits\\Application\\Contracts\\DepositReader;', '$x = DepositReader::class;', '', '')];
        yield 'unapproved same layer module edge' => ['module-edge', ...self::moduleSource('Deposits/Application', 'use App\\Modules\\Withdrawals\\Application\\Contracts\\WithdrawalReader;', '$x = WithdrawalReader::class;', '', '')];
        yield 'ProviderReversals to Deposits remains unresolved' => ['module-edge', ...self::moduleSource('ProviderReversals/Application', 'use App\\Modules\\Deposits\\Application\\Contracts\\DepositReader;', '$x = DepositReader::class;', '', '')];
        yield 'ProviderReversals to Withdrawals remains unresolved' => ['module-edge', ...self::moduleSource('ProviderReversals/Application', 'use App\\Modules\\Withdrawals\\Application\\Contracts\\WithdrawalReader;', '$x = WithdrawalReader::class;', '', '')];
        yield 'ProviderReversals to Fraud remains unresolved' => ['module-edge', ...self::moduleSource('ProviderReversals/Application', 'use App\\Modules\\Fraud\\Application\\Contracts\\FraudReader;', '$x = FraudReader::class;', '', '')];
        yield 'foreign domain import is not a contract' => ['cross-module-contract', ...self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Domain\\Agent;', '$x = Agent::class;', '', '')];
        yield 'foreign application service is not a contract' => ['cross-module-contract', ...self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Application\\AgentService;', '$x = AgentService::class;', '', '')];
        yield 'aliased foreign Eloquent model' => ['cross-module-contract', ...self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Infrastructure\\Models\\Agent as ExternalAgent;', '$x = ExternalAgent::query();', '', '')];
        yield 'grouped foreign class import' => ['cross-module-contract', ...self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Infrastructure\\Models\\{Agent as ExternalAgent, AgentProfile};', '$x = ExternalAgent::query();', '', '')];
        yield 'fully qualified foreign model' => ['cross-module-contract', ...self::moduleSource('Deposits/Application', '', '$x = \\App\\Modules\\Agents\\Infrastructure\\Models\\Agent::query();', '', '')];
        yield 'Http imports own Infrastructure' => ['layer-boundary', ...self::moduleSource('Deposits/Http/Controllers', 'use App\\Modules\\Deposits\\Infrastructure\\Repositories\\DepositRepository;', '$x = DepositRepository::class;', '', '')];
        yield 'Domain imports own Infrastructure' => ['layer-boundary', ...self::moduleSource('Deposits/Domain', 'use App\\Modules\\Deposits\\Infrastructure\\Repositories\\DepositRepository as Repository;', '$x = Repository::class;', '', '')];
        yield 'Domain fully qualified Infrastructure reference' => ['layer-boundary', ...self::moduleSource('Deposits/Domain', '', '$x = new \\App\\Modules\\Deposits\\Infrastructure\\Repositories\\DepositRepository();', '', '')];
        yield 'controller selects directly' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', 'use Illuminate\\Support\\Facades\\DB;', 'DB::select(\'SELECT 1\');', '', '')];
        yield 'controller starts transaction' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', 'use Illuminate\\Support\\Facades\\DB;', 'DB::transaction(static function (): void {});', '', '')];
        yield 'controller DB alias bypass' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', 'use Illuminate\\Support\\Facades\\DB as Database;', 'Database::table(\'deposit_requests\')->first();', '', '')];
        yield 'controller grouped DB alias bypass' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', 'use Illuminate\\Support\\Facades\\{DB as Database, Http as Client};', 'Database::table(\'deposit_requests\')->first();', '', '')];
        yield 'controller fully qualified DB bypass' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', '', '\\Illuminate\\Support\\Facades\\DB::table(\'deposit_requests\')->first();', '', '')];
        yield 'controller performs HTTP provider IO' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', 'use Illuminate\\Support\\Facades\\Http;', 'Http::post(\'https://provider.invalid/charge\', []);', '', '')];
        yield 'controller aliased HTTP provider IO' => ['controller-io', ...self::moduleSource('Deposits/Http/Controllers', 'use Illuminate\\Support\\Facades\\Http as Client;', 'Client::get(\'https://provider.invalid/status\');', '', '')];
        yield 'Reporting writes financial table' => ['read-side-financial-write', ...self::moduleSource('Reporting/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->update([\'status\' => \'CONFIRMED\']);', '', '')];
        yield 'FloatControl writes ledger table' => ['read-side-financial-write', ...self::moduleSource('FloatControl/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'agent_float_ledger_entries\')->insert([\'id\' => 1]);', '', '')];
        yield 'ReconciliationFeed mutates pending reversals' => ['read-side-financial-write', ...self::moduleSource('ReconciliationFeed/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'pending_reversals\')->delete();', '', '')];
        yield 'nonowner appends ledger' => ['ledger-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'agent_float_ledger_entries\')->insert([\'id\' => 1]);', '', '')];
        yield 'nonowner insertGetId ledger append' => ['ledger-owner', ...self::moduleSource('Withdrawals/Infrastructure', 'use Illuminate\\Support\\Facades\\DB as Database;', 'Database::table(\'agent_float_ledger_entries\')->insertGetId([\'id\' => 1]);', '', '')];
        yield 'observer writes database' => ['observer-write', ...self::moduleSource('Deposits/Infrastructure/Observers', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->update([\'status\' => \'CONFIRMED\']);', '', '')];
        yield 'observer fully qualified write' => ['observer-write', ...self::moduleSource('Deposits/Infrastructure/Observers', '', '\\Illuminate\\Support\\Facades\\DB::table(\'deposit_requests\')->insert([\'id\' => 1]);', '', '')];
        yield 'queued listener writes database' => ['listener-write', ...self::moduleSource('Deposits/Application/Listeners', 'use Illuminate\\Contracts\\Queue\\ShouldQueue; use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->update([\'status\' => \'CONFIRMED\']);', 'ShouldQueue', '')];
        yield 'queued listener aliased interface' => ['listener-write', ...self::moduleSource('Deposits/Application/Listeners', 'use Illuminate\\Contracts\\Queue\\ShouldQueue as Queued; use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->insert([\'id\' => 1]);', 'Queued', '')];
        yield 'queued listener grouped interface' => ['listener-write', ...self::moduleSource('Deposits/Application/Listeners', 'use Illuminate\\Contracts\\Queue\\{ShouldQueue as Queued}; use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->delete();', 'Queued', '')];
        yield 'queued listener fully qualified interface' => ['listener-write', ...self::moduleSource('Deposits/Application/Listeners', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->delete();', '\\Illuminate\\Contracts\\Queue\\ShouldQueue', '')];
        yield 'env helper outside config' => ['env-location', ...self::moduleSource('Deposits/Application', '', '$x = env(\'APP_ENV\');', '', '')];
        yield 'fully qualified env outside config' => ['env-location', ...self::moduleSource('Deposits/Application', '', '$x = \\env(\'APP_ENV\');', '', '')];
        yield 'decimal function outside money kernel' => ['decimal-location', ...self::moduleSource('Deposits/Domain', '', '$x = bcadd(\'1.00\', \'2.00\', 2);', '', '')];
        yield 'fully qualified decimal function outside money kernel' => ['decimal-location', ...self::moduleSource('Deposits/Domain', '', '$x = \\bccomp(\'1.00\', \'2.00\', 2);', '', '')];
        yield 'HTTP inside transaction' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Support\\Facades\\{DB, Http};', 'DB::transaction(static function (): void { Http::post(\'https://provider.invalid/charge\', []); });', '', '')];
        yield 'queue inside transaction' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Support\\Facades\\{DB, Queue};', 'DB::transaction(static function (): void { Queue::push(new \\stdClass()); });', '', '')];
        yield 'bus dispatch inside transaction' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Support\\Facades\\{DB, Bus};', 'DB::transaction(static function (): void { Bus::dispatch(new \\stdClass()); });', '', '')];
        yield 'Redis inside transaction' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Support\\Facades\\{DB, Redis};', 'DB::transaction(static function (): void { Redis::set(\'key\', \'value\'); });', '', '')];
        yield 'transaction alias and side effect alias' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Support\\Facades\\DB as Database; use Illuminate\\Support\\Facades\\Http as ProviderHttp;', 'Database::transaction(static function (): void { ProviderHttp::get(\'https://provider.invalid/status\'); });', '', '')];
        yield 'fully qualified side effect and transaction' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', '', '\\Illuminate\\Support\\Facades\\DB::transaction(static function (): void { \\Illuminate\\Support\\Facades\\Queue::push(new \\stdClass()); });', '', '')];
        yield 'arrow transaction side effect' => ['transaction-side-effect', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Support\\Facades\\{DB, Http};', 'DB::transaction(fn () => Http::get(\'https://provider.invalid/status\'));', '', '')];
        yield 'raw feature table check outside owner' => ['feature-owner', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'tenant_features\')->where(\'feature_key\', \'deposits\')->exists();', '', '')];
        yield 'foreign FeatureToggles implementation check' => ['feature-owner', ...self::moduleSource('Deposits/Application', 'use App\\Modules\\FeatureToggles\\Infrastructure\\Models\\TenantFeature;', '$x = TenantFeature::query()->exists();', '', '')];
        yield 'foreign table query' => ['foreign-table', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'agents\')->first();', '', '')];
        yield 'foreign table write' => ['foreign-table', ...self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'withdrawal_requests\')->insert([\'id\' => 1]);', '', '')];
        yield 'Eloquent model in Domain' => ['eloquent-location', ...self::moduleSource('Deposits/Domain', 'use Illuminate\\Database\\Eloquent\\Model;', '', '', 'Model')];
        yield 'Eloquent model in Application with alias' => ['eloquent-location', ...self::moduleSource('Deposits/Application', 'use Illuminate\\Database\\Eloquent\\Model as EloquentModel;', '', '', 'EloquentModel')];
        yield 'Eloquent model fully qualified outside infrastructure' => ['eloquent-location', ...self::moduleSource('Deposits/Domain', '', '', '', '\\Illuminate\\Database\\Eloquent\\Model')];
    }

    public static function allowedSources(): iterable
    {
        yield 'transaction may call typed pure guards across allowed contracts' => [
            'app/Modules/Deposits/Application/Fixture.php',
            <<<'PHP'
            <?php
            declare(strict_types=1);
            namespace App\Modules\Deposits\Application;
            use App\Modules\Limits\Application\Contracts\LimitResolver;
            use App\Modules\Authorization\Application\Contracts\ApprovalReader;
            use App\Modules\ProviderIntegrations\Application\Contracts\InboxReader;
            use App\Modules\Agents\Application\Contracts\EligibilityReader;
            use Illuminate\Support\Facades\DB;
            final class Fixture
            {
                public function run(
                    LimitResolver $limits,
                    ApprovalReader $approvals,
                    InboxReader $inbox,
                    EligibilityReader $eligibility,
                ): void {
                    DB::transaction(static function () use ($limits, $approvals, $inbox, $eligibility): void {
                        $limit = $limits->resolve(1);
                        $approved = $approvals->allows(1);
                        $callback = $inbox->find(1);
                        $eligible = $eligibility->eligible(1);
                    });
                }
            }
            PHP,
        ];

        yield 'application composition root may wire a module policy' => [
            'app/Providers/AppServiceProvider.php',
            <<<'PHP'
            <?php
            declare(strict_types=1);
            namespace App\Providers;
            use App\Modules\SystemHealth\Http\Policies\HealthPolicy;
            use Illuminate\Support\Facades\Gate;
            use Illuminate\Support\ServiceProvider;
            final class AppServiceProvider extends ServiceProvider
            {
                public function boot(): void
                {
                    Gate::define('health.read', [HealthPolicy::class, 'read']);
                }
            }
            PHP,
        ];

        yield 'Reporting may write owned report artifact' => self::moduleSource('Reporting/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'report_captures\')->insert([\'id\' => 1]);');
        yield 'FloatControl may write owned daily read model' => self::moduleSource('FloatControl/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'rpt_tenant_float_control_daily\')->insert([\'id\' => 1]);');
        yield 'lower layer contract is allowed' => self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Application\\Contracts\\AgentReader;', '$x = AgentReader::class;', '', '');
        yield 'aliased contract is allowed' => self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Application\\Contracts\\AgentReader as Reader;', '$x = Reader::class;', '', '');
        yield 'grouped contracts are allowed' => self::moduleSource('Deposits/Application', 'use App\\Modules\\Agents\\Application\\Contracts\\{AgentReader, AgentWriter as Writer};', '$x = AgentReader::class; $y = Writer::class;', '', '');
        yield 'fully qualified contract is allowed' => self::moduleSource('Deposits/Application', '', '$x = \\App\\Modules\\Agents\\Application\\Contracts\\AgentReader::class;', '', '');
        yield 'Deposits to Routing contract exception' => self::moduleSource('Deposits/Application', 'use App\\Modules\\Routing\\Application\\Contracts\\Router;', '$x = Router::class;', '', '');
        yield 'Withdrawals to Routing contract exception' => self::moduleSource('Withdrawals/Application', 'use App\\Modules\\Routing\\Application\\Contracts\\Router;', '$x = Router::class;', '', '');
        yield 'CustomizedDeposits to Deposits contract exception' => self::moduleSource('CustomizedDeposits/Application', 'use App\\Modules\\Deposits\\Application\\Contracts\\DepositWriter;', '$x = DepositWriter::class;', '', '');
        yield 'Audit contract universal exception' => self::moduleSource('Tenancy/Application', 'use App\\Modules\\Audit\\Application\\Contracts\\AuditWriter;', '$x = AuditWriter::class;', '', '');
        yield 'controller delegates via own application contract' => self::moduleSource('Deposits/Http/Controllers', 'use App\\Modules\\Deposits\\Application\\Contracts\\DepositReader;', '$x = DepositReader::class;', '', '');
        yield 'Domain uses own value object' => self::moduleSource('Deposits/Domain', 'use App\\Modules\\Deposits\\Domain\\DepositReference;', '$x = DepositReference::class;', '', '');
        yield 'Infrastructure owns own table access' => self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'deposit_requests\')->first();', '', '');
        // Illustrative published read-model names; these fixtures define no business view contract.
        yield 'Reporting published read-model read is allowed' => self::moduleSource('Reporting/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'rpt_deposit_summary\')->first();', '', '');
        yield 'Reconciliation published read-model read is allowed' => self::moduleSource('Reconciliation/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'rpt_withdrawal_summary\')->first();', '', '');
        yield 'ledger owner may append' => self::moduleSource('FloatLedger/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'agent_float_ledger_entries\')->insert([\'id\' => 1]);', '', '');
        yield 'FeatureToggles owns feature reads' => self::moduleSource('FeatureToggles/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::table(\'tenant_features\')->exists();', '', '');
        yield 'feature consumer uses owner contract' => self::moduleSource('Deposits/Application', 'use App\\Modules\\FeatureToggles\\Application\\Contracts\\FeatureGate;', '$x = FeatureGate::class;', '', '');
        yield 'database-only transaction is allowed' => self::moduleSource('Deposits/Infrastructure', 'use Illuminate\\Support\\Facades\\DB;', 'DB::transaction(static function (): void { DB::table(\'deposit_requests\')->insert([\'id\' => 1]); });', '', '');
        yield 'observer without writes is allowed' => self::moduleSource('Deposits/Infrastructure/Observers', '', '$x = 1;', '', '');
        yield 'queued listener without writes is allowed' => self::moduleSource('Deposits/Application/Listeners', 'use Illuminate\\Contracts\\Queue\\ShouldQueue;', '$x = 1;', 'ShouldQueue', '');
        yield 'Eloquent model in Infrastructure' => self::moduleSource('Deposits/Infrastructure/Models', 'use Illuminate\\Database\\Eloquent\\Model;', '', '', 'Model');
    }

    private function scanner(): ArchitectureScanner
    {
        $policy = require dirname(__DIR__, 2) . '/tools/architecture/policy.php';
        // Explicit test-only published bindings, not invented production views.
        $policy['table_owners']['rpt_deposit_summary'] = 'Reporting';
        $policy['table_owners']['rpt_withdrawal_summary'] = 'Reconciliation';
        return new ArchitectureScanner($policy);
    }

    /** @return array{string, string} */
    private static function moduleSource(
        string $modulePath,
        string $imports,
        string $body,
        string $implements = '',
        string $extends = '',
    ): array {
        return [
            'app/Modules/' . $modulePath . '/Fixture.php',
            self::source('App\\Modules\\' . str_replace('/', '\\', $modulePath), $imports, $body, $implements, $extends),
        ];
    }

    private static function source(
        string $namespace,
        string $imports,
        string $body,
        string $implements = '',
        string $extends = '',
    ): string {
        $inheritance = $extends === '' ? '' : ' extends ' . $extends;
        $interfaces = $implements === '' ? '' : ' implements ' . $implements;

        return "<?php\ndeclare(strict_types=1);\nnamespace " . $namespace . ";\n"
            . $imports . "\nclass Fixture" . $inheritance . $interfaces . "\n{\n"
            . "    public function run(): void\n    {\n        " . $body . "\n    }\n}\n";
    }

    /** @param array<array{rule: string, file: string, line: int, message: string}> $violations */
    private function assertDiagnosticShape(string $relativePath, array $violations): void
    {
        foreach ($violations as $violation) {
            self::assertArrayHasKey('rule', $violation);
            self::assertArrayHasKey('file', $violation);
            self::assertArrayHasKey('line', $violation);
            self::assertArrayHasKey('message', $violation);
            self::assertIsString($violation['rule']);
            self::assertNotSame('', $violation['rule']);
            self::assertSame($relativePath, $violation['file']);
            self::assertIsInt($violation['line']);
            self::assertGreaterThanOrEqual(1, $violation['line']);
            self::assertIsString($violation['message']);
            self::assertNotSame('', $violation['message']);
        }
    }
}
