<?php

declare(strict_types=1);

namespace Tests\Architecture;

use LalaPay\Architecture\ArchitectureScanner;
use LalaPay\Standards\StandardsScanner;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

/** Parser-only cases for S1B-E002-SEM-003-F01/F02/F03; input PHP is never executed. */
final class ReviewerSqlRegressionTest extends TestCase
{
    #[DataProvider('cases')]
    public function test_local_sql_ownership_and_mutation_rules(string $module, string $body, ?string $expected): void
    {
        $path = 'app/Modules/'.$module.'/Infrastructure/Repositories/Probe.php';
        $source = "<?php\ndeclare(strict_types=1);\nnamespace App\\Modules\\{$module}\\Infrastructure\\Repositories;\n"
            ."use Illuminate\\Support\\Facades\\DB;\n".$body;
        $diagnostics = [
            ...(new ArchitectureScanner(require dirname(__DIR__, 2).'/tools/architecture/policy.php'))->inspectSource($path, $source),
            ...(new StandardsScanner())->inspectSource($path, $source),
        ];
        if ($expected === null) {
            self::assertSame([], $diagnostics);
        } else {
            self::assertContains($expected, array_column($diagnostics, 'rule'), json_encode($diagnostics, JSON_PRETTY_PRINT));
        }
    }

    public static function cases(): iterable
    {
        foreach (['', " \t\n", '/* trace */ ', "-- trace\n", "/* outer /* inner */ end */\n-- tail\n"] as $i => $prefix) {
            yield 'F01 financial write prefix '.$i => ['Reporting', 'DB::statement('.var_export($prefix.'UPDATE deposit_requests SET status = ? WHERE id = ?', true).", ['CONFIRMED', 1]);", 'read-side-financial-write'];
            yield 'F01 owned read prefix '.$i => ['Reporting', 'DB::select('.var_export($prefix.'SELECT id FROM report_captures WHERE id = ?', true).', [1]);', null];
        }
        yield 'F01 unterminated comment rejects unknown SQL' => ['Reporting', "DB::statement('/* broken UPDATE deposit_requests SET status = ?');", 'foreign-table'];
        yield 'F01 unsupported statement does not bypass inspection' => ['Reporting', "DB::statement('EXPLAIN ANALYZE UPDATE deposit_requests SET status = ?', ['CONFIRMED']);", 'foreign-table'];
        yield 'F01 harmless comment markers inside literal' => ['Reporting', 'DB::select('.var_export("SELECT '/* UPDATE deposit_requests SET x = 1 */ -- text' AS note FROM report_captures", true).');', null];
        yield 'F01 harmless dollar quoted literal' => ['Reporting', 'DB::select('.var_export('SELECT $$ UPDATE deposit_requests SET x = 1 $$ AS note FROM report_captures', true).');', null];
        yield 'F01 quoted identifiers after comment' => ['Reporting', 'DB::statement('.var_export('/* note */ UPDATE "deposit_requests" SET status = ?', true).", ['CONFIRMED']);", 'read-side-financial-write'];
        foreach (['join', 'joinWhere', 'leftJoin', 'leftJoinWhere', 'rightJoin', 'rightJoinWhere', 'crossJoin'] as $join) {
            yield 'F02 foreign '.$join => ['Reporting', "DB::table('report_captures')->{$join}('deposit_requests', 'deposit_requests.tenant_id', '=', 'report_captures.tenant_id')->get();", 'foreign-table'];
            yield 'F02 feature '.$join => ['Deposits', "DB::table('deposit_requests')->{$join}('tenant_features', 'tenant_features.tenant_id', '=', 'deposit_requests.tenant_id')->get();", 'feature-owner'];
            yield 'F02 owned '.$join => ['Reporting', "DB::table('report_captures')->{$join}('report_capture_rows', 'report_capture_rows.capture_id', '=', 'report_captures.id')->get();", null];
        }
        yield 'F02 named argument order' => ['Reporting', "DB::table('report_captures')->join(first: 'deposit_requests.id', table: 'deposit_requests')->get();", 'foreign-table'];
        yield 'F02 dynamic table' => ['Reporting', "function probe(string \$table): void { DB::table('report_captures')->join(\$table)->get(); }", 'foreign-table'];
        yield 'F02 unregistered table owner' => ['Reporting', "DB::table('report_captures')->join('unregistered_owner')->get();", 'foreign-table'];
        foreach (['joinSub', 'leftJoinSub', 'rightJoinSub', 'joinLateral', 'leftJoinLateral'] as $join) {
            yield 'F02 foreign subquery '.$join => ['Reporting', "DB::table('report_captures')->{$join}(DB::table('deposit_requests')->select('id'), 'rows')->get();", 'foreign-table'];
            yield 'F02 owned subquery '.$join => ['Reporting', "DB::table('report_captures')->{$join}(DB::table('report_capture_rows')->select('id'), 'rows')->get();", null];
        }
        yield 'F02 literal subquery foreign' => ['Reporting', "DB::table('report_captures')->joinSub('/* trace */ SELECT id FROM deposit_requests', 'rows')->get();", 'foreign-table'];
        yield 'F02 literal subquery owned' => ['Reporting', "DB::table('report_captures')->joinSub('SELECT id FROM report_capture_rows', 'rows')->get();", null];
        yield 'F02 unknown subquery factory' => ['Reporting', "DB::table('report_captures')->joinSub(make_unknown_query(), 'rows')->get();", 'foreign-table'];
        foreach (['$predicate .= $id;', '$predicate = $predicate . $id;', '$predicate = "id = " . $id;', '$predicate++;', '++$predicate;', '$predicate -= 1;'] as $i => $mutation) {
            yield 'F03 mutation '.$i => ['Deposits', 'function probe(string $id): void { $predicate = "id = ?"; '.$mutation.' DB::table("deposit_requests")->whereRaw($predicate)->get(); }', 'sql-literal-bindings'];
        }
        yield 'F03 safe local bound literal' => ['Deposits', 'function probe(string $id): void { $predicate = "id = ?"; DB::table("deposit_requests")->whereRaw($predicate, [$id])->get(); }', null];
        yield 'F03 direct concat' => ['Deposits', 'function probe(string $id): void { DB::table("deposit_requests")->whereRaw("id = " . $id)->get(); }', 'sql-literal-bindings'];
        yield 'F03 explicit safe reassignment restores literal' => ['Deposits', 'function probe(string $id): void { $predicate = "id = "; $predicate .= $id; $predicate = "id = ?"; DB::table("deposit_requests")->whereRaw($predicate, [$id])->get(); }', null];
        yield 'F03 local property append' => ['Deposits', 'class Probe { private string $predicate; public function run(string $id): void { $this->predicate = "id = "; $this->predicate .= $id; DB::table("deposit_requests")->whereRaw($this->predicate)->get(); } }', 'sql-literal-bindings'];
        foreach (['Deposits', 'Withdrawals', 'Fraud'] as $target) {
            yield 'SUP006 denied edge '.$target => ['ProviderReversals', 'use App\\Modules\\'.$target.'\\Application\\Contracts\\Reader; $name = Reader::class;', 'module-edge'];
        }
    }
}
