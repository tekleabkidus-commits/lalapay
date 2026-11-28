<?php

declare(strict_types=1);

namespace LalaPay\Architecture;

use PhpParser\Error;
use PhpParser\Node;
use PhpParser\Node\Expr;
use PhpParser\Node\Name;
use PhpParser\Node\Scalar;
use PhpParser\Node\Stmt;
use PhpParser\NodeTraverser;
use PhpParser\NodeVisitor\NameResolver;
use PhpParser\ParserFactory;

/**
 * Conservative syntax-level enforcement, not a proof of runtime closure purity.
 * Names are resolved by nikic/php-parser; receiver/table inference is local.
 * The scanner never executes a scanned file.
 */
final class ArchitectureScanner
{
    /** @var array<string, array{eloquent: bool, table: ?string}> */
    private array $classes = [];
    /** @var list<array{rule:string,file:string,line:int,message:string}> */
    private array $violations = [];
    private string $file = '';

    public function __construct(private readonly array $policy)
    {
    }

    /** @return list<array{rule:string,file:string,line:int,message:string}> */
    public function inspectSource(string $relativePath, string $source): array
    {
        $this->classes = [];
        return $this->inspect($relativePath, $source);
    }

    /**
     * Scans only production PHP under app/config/routes. Symlinks are not followed.
     * Tests and negative fixtures must be passed explicitly to inspectSource().
     * @return list<array{rule:string,file:string,line:int,message:string}>
     */
    public function inspectRoot(string $root): array
    {
        $this->classes = [];
        $files = [];
        $root = rtrim(str_replace('\\', '/', $root), '/');
        if (!is_dir($root)) {
            throw new \InvalidArgumentException('Application root does not exist.');
        }
        foreach (['app', 'config', 'routes'] as $directory) {
            $path = $root . '/' . $directory;
            if (!is_dir($path)) {
                continue;
            }
            $iterator = new \RecursiveIteratorIterator(
                new \RecursiveDirectoryIterator($path, \FilesystemIterator::SKIP_DOTS),
            );
            foreach ($iterator as $file) {
                if ($file->isLink() || !$file->isFile() || strtolower($file->getExtension()) !== 'php') {
                    continue;
                }
                $absolute = str_replace('\\', '/', $file->getPathname());
                $files[substr($absolute, strlen($root) + 1)] = $absolute;
            }
        }
        ksort($files);
        // Index model declarations first, so input file ordering cannot affect checks.
        foreach ($files as $path => $absolute) {
            try {
                $this->indexClasses($this->parse($this->read($absolute)));
            } catch (Error) {
                // The second pass emits parse-error with its exact source location.
            }
        }
        $all = [];
        foreach ($files as $path => $absolute) {
            array_push($all, ...$this->inspect($path, $this->read($absolute)));
        }
        return $all;
    }

    private function read(string $path): string
    {
        $source = file_get_contents($path);
        if ($source === false) {
            throw new \RuntimeException('Cannot read architecture input: ' . $path);
        }
        return $source;
    }

    /** @return list<Node> */
    private function parse(string $source): array
    {
        $nodes = (new ParserFactory())->createForNewestSupportedVersion()->parse($source) ?? [];
        $traverser = new NodeTraverser();
        $traverser->addVisitor(new NameResolver(null, ['preserveOriginalNames' => true]));
        return $traverser->traverse($nodes);
    }

    private function inspect(string $path, string $source): array
    {
        $this->file = ltrim(str_replace('\\', '/', $path), '/');
        $this->violations = [];
        try {
            $nodes = $this->parse($source);
        } catch (Error $error) {
            return [[
                'rule' => 'parse-error',
                'file' => $this->file,
                'line' => max(1, $error->getStartLine()),
                'message' => 'PHP parse failed: ' . $error->getRawMessage(),
            ]];
        }
        $this->indexClasses($nodes);
        preg_match('~^app/Modules/([^/]+)/([^/]+)~', $this->file, $matches);
        $module = $matches[1] ?? null;
        $layer = $matches[2] ?? null;
        if ($module !== null && !array_key_exists($module, $this->policy['modules'])) {
            $this->add('module-inventory', 1, 'Module is absent from the canonical inventory: ' . $module);
        }
        $context = [
            'module' => $module,
            'layer' => $layer,
            'class' => null,
            'properties' => [],
            'variables' => [],
            'closures' => [],
            'controller' => $layer === 'Http' && str_contains($this->file, '/Controllers/'),
            'observer' => str_contains($this->file, '/Observers/'),
            'listener' => false,
            'transaction' => false,
        ];
        $this->walkList($nodes, $context);
        $unique = [];
        foreach ($this->violations as $violation) {
            $unique[$violation['rule'] . ':' . $violation['line'] . ':' . $violation['message']] = $violation;
        }
        $result = array_values($unique);
        usort($result, static fn (array $a, array $b): int => [$a['line'], $a['rule'], $a['message']] <=> [$b['line'], $b['rule'], $b['message']]);
        return $result;
    }

    private function indexClasses(array $nodes): void
    {
        foreach ($nodes as $node) {
            if (!$node instanceof Node) {
                continue;
            }
            if ($node instanceof Stmt\Class_ && $node->name !== null) {
                $name = isset($node->namespacedName) ? $node->namespacedName->toString() : $node->name->toString();
                $parent = $node->extends !== null ? $this->name($node->extends) : '';
                $table = null;
                foreach ($node->getProperties() as $property) {
                    foreach ($property->props as $item) {
                        if ($item->name->toString() === 'table' && $item->default instanceof Scalar\String_) {
                            $table = $item->default->value;
                        }
                    }
                }
                $this->classes[$name] = [
                    'eloquent' => $this->eloquentType($parent) || str_contains($name, '\\Infrastructure\\Eloquent\\'),
                    'table' => $table,
                ];
            }
            foreach ($node->getSubNodeNames() as $key) {
                $value = $node->$key;
                if ($value instanceof Node) {
                    $this->indexClasses([$value]);
                } elseif (is_array($value)) {
                    $this->indexClasses($value);
                }
            }
        }
    }

    private function walkList(array $nodes, array &$context): void
    {
        foreach ($nodes as $node) {
            if ($node instanceof Node) {
                $this->walk($node, $context);
            }
        }
    }

    private function walk(Node $node, array &$context): void
    {
        if ($node instanceof Stmt\Namespace_) {
            $namespace = $node->name?->toString() ?? '';
            $declared = $this->moduleOf($namespace);
            if ($declared !== null && !array_key_exists($declared, $this->policy['modules'])) {
                $this->add('module-inventory', $node, 'Namespace declares unknown module: ' . $declared);
            }
            if ($declared !== null && $context['module'] !== null && $declared !== $context['module']) {
                $this->add('module-inventory', $node, 'Namespace module does not match its filesystem module.');
            }
            $this->walkList($node->stmts, $context);
            return;
        }
        if ($node instanceof Stmt\Use_) {
            foreach ($node->uses as $use) {
                if ($node->type === Stmt\Use_::TYPE_NORMAL) {
                    $this->checkReference($use->name->toString(), $use, $context);
                }
            }
            return;
        }
        if ($node instanceof Stmt\GroupUse) {
            foreach ($node->uses as $use) {
                $type = $use->type === Stmt\Use_::TYPE_UNKNOWN ? $node->type : $use->type;
                if ($type === Stmt\Use_::TYPE_NORMAL) {
                    $this->checkReference($node->prefix->toString() . '\\' . $use->name->toString(), $use, $context);
                }
            }
            return;
        }
        if ($node instanceof Stmt\ClassLike) {
            $inner = $context;
            $inner['class'] = isset($node->namespacedName) ? $node->namespacedName->toString() : null;
            $inner['observer'] = $context['observer'] || ($node->name !== null && str_ends_with($node->name->toString(), 'Observer'));
            $inner['controller'] = $context['controller'] || ($node->name !== null && str_ends_with($node->name->toString(), 'Controller'));
            $queued = false;
            if ($node instanceof Stmt\Class_) {
                foreach ($node->implements as $interface) {
                    $queued = $queued || in_array($this->name($interface), [
                        'Illuminate\\Contracts\\Queue\\ShouldQueue',
                        'Illuminate\\Contracts\\Queue\\ShouldQueueAfterCommit',
                    ], true);
                }
                if ($node->extends !== null && $this->eloquentType($this->name($node->extends)) && $context['layer'] !== 'Infrastructure') {
                    $this->add('eloquent-location', $node, 'Eloquent models belong in their module Infrastructure layer.');
                }
                foreach ($node->getProperties() as $property) {
                    foreach ($property->props as $item) {
                        $inner['properties'][$item->name->toString()] = $this->typeInfo($property->type, $inner);
                    }
                }
                foreach ($node->getMethods() as $method) {
                    if (strtolower($method->name->toString()) === '__construct') {
                        foreach ($method->params as $param) {
                            if ($param->flags !== 0 && is_string($param->var->name)) {
                                $inner['properties'][$param->var->name] = $this->typeInfo($param->type, $inner);
                            }
                        }
                    }
                }
            }
            $inner['listener'] = $queued && (
                str_contains($this->file, '/Listeners/')
                || ($node->name !== null && str_ends_with($node->name->toString(), 'Listener'))
            );
            foreach ($node->getSubNodeNames() as $key) {
                $value = $node->$key;
                if ($value instanceof Node) {
                    $this->walk($value, $inner);
                } elseif (is_array($value)) {
                    $this->walkList($value, $inner);
                }
            }
            return;
        }
        if ($node instanceof Stmt\ClassMethod || $node instanceof Stmt\Function_ || $node instanceof Expr\Closure || $node instanceof Expr\ArrowFunction) {
            $inner = $context;
            if (!$node instanceof Expr\Closure && !$node instanceof Expr\ArrowFunction) {
                $inner['variables'] = [];
                $inner['closures'] = [];
            }
            foreach ($node->params as $param) {
                if (is_string($param->var->name)) {
                    $inner['variables'][$param->var->name] = $this->typeInfo($param->type, $inner);
                }
            }
            foreach ($node->getSubNodeNames() as $key) {
                $value = $node->$key;
                if ($value instanceof Node) {
                    $this->walk($value, $inner);
                } elseif (is_array($value)) {
                    $this->walkList($value, $inner);
                }
            }
            return;
        }
        if ($node instanceof Name) {
            $this->checkReference($this->name($node), $node, $context);
            return;
        }
        if ($node instanceof Expr\Assign) {
            if ($node->var instanceof Expr\Variable && is_string($node->var->name)) {
                $context['variables'][$node->var->name] = $this->expressionInfo($node->expr, $context);
                if ($node->expr instanceof Expr\Closure || $node->expr instanceof Expr\ArrowFunction) {
                    $context['closures'][$node->var->name] = $node->expr;
                }
            } elseif ($node->var instanceof Expr\PropertyFetch && $node->var->var instanceof Expr\Variable
                && $node->var->var->name === 'this' && $node->var->name instanceof Node\Identifier) {
                $context['properties'][$node->var->name->toString()] = $this->expressionInfo($node->expr, $context);
            }
        }
        if ($node instanceof Expr\FuncCall || $node instanceof Expr\StaticCall || $node instanceof Expr\MethodCall || $node instanceof Expr\NullsafeMethodCall) {
            $this->checkCall($node, $context);
            $transaction = $this->isTransactionCall($node, $context);
            foreach ($node->getSubNodeNames() as $key) {
                $value = $node->$key;
                if ($key === 'args') {
                    foreach ($value as $argument) {
                        if (!$argument instanceof Node\Arg) {
                            continue;
                        }
                        $inner = $context;
                        if ($transaction && ($argument->value instanceof Expr\Closure || $argument->value instanceof Expr\ArrowFunction)) {
                            $inner['transaction'] = true;
                        }
                        if ($transaction && $argument->value instanceof Expr\Variable && is_string($argument->value->name)
                            && isset($context['closures'][$argument->value->name])) {
                            $inner['transaction'] = true;
                            $this->walk($context['closures'][$argument->value->name], $inner);
                        }
                        $this->walk($argument, $inner);
                    }
                } elseif ($value instanceof Node) {
                    $this->walk($value, $context);
                } elseif (is_array($value)) {
                    $this->walkList($value, $context);
                }
            }
            return;
        }
        foreach ($node->getSubNodeNames() as $key) {
            $value = $node->$key;
            if ($value instanceof Node) {
                $this->walk($value, $context);
            } elseif (is_array($value)) {
                $this->walkList($value, $context);
            }
        }
    }

    private function checkReference(string $name, Node $node, array $context): void
    {
        $name = ltrim($name, '\\');
        $target = $this->moduleOf($name);
        $source = $context['module'];
        if ($target === 'FeatureToggles' && $source !== 'FeatureToggles' && !str_starts_with($this->file, 'app/Providers/')
            && !str_starts_with($name, 'App\\Modules\\FeatureToggles\\Application\\Contracts\\')) {
            $this->add('feature-owner', $node, 'Feature policy implementation is private to FeatureToggles; use FeatureGate.');
        }
        if ($target !== null && !array_key_exists($target, $this->policy['modules'])) {
            $this->add('module-inventory', $node, 'Referenced module is absent from canonical inventory: ' . $target);
        }
        if (in_array($context['layer'], ['Http', 'Domain'], true)
            && (str_contains($name, '\\Infrastructure\\') || ($context['layer'] === 'Domain' && str_contains($name, '\\Http\\')))) {
            $this->add('layer-boundary', $node, $context['layer'] . ' cannot depend on Http/Infrastructure implementation details.');
        }
        if ($context['layer'] === 'Domain' && ($this->databaseType($name) || $this->networkType($name))) {
            $this->add('layer-boundary', $node, 'Domain cannot depend on database/network infrastructure.');
        }
        if ($target === null || $source === $target) {
            return;
        }
        // Application-level providers compose modules and policies; they are not module callers.
        // This structural exception does not apply to Kernel/Support or module providers.
        if ($source === null && str_starts_with($this->file, 'app/Providers/')) {
            return;
        }
        if (!str_starts_with($name, 'App\\Modules\\' . $target . '\\Application\\Contracts\\')) {
            $this->add('cross-module-contract', $node, 'Cross-module references must use the owner Application/Contracts API: ' . $name);
        }
        if ($source === null) {
            if (str_starts_with($this->file, 'app/Kernel/') || str_starts_with($this->file, 'app/Support/')) {
                $this->add('module-edge', $node, 'Kernel/Support cannot acquire a module dependency.');
            }
            return;
        }
        if (!isset($this->policy['modules'][$source], $this->policy['modules'][$target])) {
            return;
        }
        // Audit is an explicit write-only API exception in implementation/02 §2.
        $allowed = $target === 'Audit'
            || $this->policy['modules'][$target] < $this->policy['modules'][$source]
            || in_array($target, $this->policy['same_layer'][$source] ?? [], true);
        // FeatureToggles has the narrower explicit Kernel + Authorization dependency.
        if ($source === 'FeatureToggles' && !in_array($target, ['Authorization', 'Audit'], true)) {
            $allowed = false;
        }
        if (in_array($source . '->' . $target, $this->policy['disputed_edges'], true)) {
            $allowed = false;
        }
        if (!$allowed) {
            $this->add('module-edge', $node, 'Dependency edge is forbidden or unresolved: ' . $source . '->' . $target);
        }
    }

    private function checkCall(Expr $node, array $context): void
    {
        $method = $this->callName($node);
        $info = $this->callReceiver($node, $context);
        $type = $info['type'];
        $secretStore = in_array(strtolower($type), [
            'app\\kernel\\secrets\\secretstore',
            'app\\kernel\\secrets\\inmemorylocalsecretstore',
            'app\\kernel\\secrets\\unavailablesecretstore',
        ], true);
        if ($secretStore && strtolower($method) === 'read' && $this->file !== 'app/Kernel/Secrets/SecretResolver.php') {
            $this->add('secret-access-path', $node, 'Registered secret adapters are read only through the audited SecretResolver.');
        }
        $isFunction = $node instanceof Expr\FuncCall;
        $shortFunction = $isFunction ? strtolower(substr(strrchr('\\' . $method, '\\'), 1)) : '';
        if ($isFunction && $shortFunction === 'env' && !str_starts_with($this->file, 'config/')) {
            $this->add('env-location', $node, 'Environment variables may be read only from config files.');
        }
        if ($isFunction && preg_match('/^bc(?:add|sub|mul|div|mod|pow|powmod|sqrt|comp|scale|round|floor|ceil)$/i', $shortFunction)
            && !str_starts_with($this->file, 'app/Kernel/Shared/Money/')) {
            $this->add('decimal-location', $node, 'BCMath is centralized in Kernel/Shared/Money.');
        }
        $database = $this->databaseType($type) || $info['table'] !== null;
        $network = $this->networkType($type) || ($isFunction && $this->sideEffectFunction($shortFunction));
        if ($context['controller'] && ($database || $network || str_starts_with($type, 'App\\Modules\\ProviderIntegrations\\'))) {
            $this->add('controller-io', $node, 'Controllers call application handlers; database/provider/transport IO is prohibited.');
        }
        $write = !$isFunction && in_array(strtolower($method), $this->policy['write_methods'], true)
            && ($database || $context['observer'] || $context['listener']);
        if ($write) {
            $this->checkWrite($info['table'], $node, $context);
        }
        if (!$isFunction && $database && in_array(strtolower($method), [
            'table', 'from', 'join', 'joinwhere', 'leftjoin', 'leftjoinwhere',
            'rightjoin', 'rightjoinwhere', 'crossjoin',
        ], true)) {
            $table = $this->literal($this->argument($node, ['table'], 0));
            if ($table !== null) {
                $this->checkTable($table, $node, $context);
            } elseif ($context['module'] !== null) {
                $this->add('foreign-table', $node, 'Dynamic table ownership cannot be verified; use an owner contract or a static table.');
            }
        }
        if (!$isFunction && $database && in_array(strtolower($method), [
            'joinsub', 'leftjoinsub', 'rightjoinsub', 'joinlateral', 'leftjoinlateral',
        ], true)) {
            $query = $this->argument($node, ['query'], 0);
            $literal = $this->literal($query);
            $queryInfo = $this->expressionInfo($query, $context);
            if ($literal !== null) {
                $normalized = $this->sqlForInspection($literal);
                if ($normalized !== null && preg_match('/^\s*(?:select|with)\b/i', $normalized)) {
                    $this->checkSql($normalized, $node, $context);
                } else {
                    $this->add('foreign-table', $node, 'Subquery ownership requires inspectable static SELECT SQL.');
                }
            } elseif ($queryInfo['table'] !== null) {
                $this->checkTable($queryInfo['table'], $node, $context);
            } elseif ($context['module'] !== null) {
                $this->add('foreign-table', $node, 'Dynamic subquery ownership cannot be verified.');
            }
        }
        if (!$isFunction && $database && in_array(strtolower($method), ['select', 'selectone', 'statement', 'unprepared', 'affectingstatement', 'insert', 'update', 'delete'], true)) {
            $literal = $this->literal($this->argument($node, ['query', 'sql', 'statement'], 0));
            $sql = $literal !== null ? $this->sqlForInspection($literal) : null;
            if ($sql !== null && preg_match('/^\s*(?:select|with|insert|update|delete|truncate|alter|drop|create)\b/i', $sql)) {
                $this->checkSql($sql, $node, $context);
            } elseif ($info['table'] === null && $context['module'] !== null
                && in_array(strtolower($method), ['select', 'selectone', 'statement', 'unprepared', 'affectingstatement'], true)) {
                $this->add('foreign-table', $node, 'Dynamic SQL ownership cannot be verified; use static parameterized SQL.');
            }
        }
        if ($context['module'] !== 'FeatureToggles') {
            if (str_starts_with($type, 'Laravel\\Pennant\\')
                || ($isFunction && in_array($shortFunction, ['feature', 'feature_enabled', 'is_feature_enabled'], true))) {
                $this->add('feature-owner', $node, 'Feature policy must be resolved by the FeatureToggles FeatureGate contract.');
            }
            if ($isFunction && $shortFunction === 'config') {
                $key = $this->literal($node->args[0]->value ?? null);
                if ($key !== null && (str_starts_with($key, 'features.') || str_starts_with($key, 'modules.featuretoggles.'))) {
                    $this->add('feature-owner', $node, 'Direct feature configuration evaluation bypasses FeatureGate.');
                }
            }
        }
        $providerEffect = str_starts_with($type, 'App\\Modules\\ProviderIntegrations\\')
            && in_array(strtolower($method), ['creditplayer', 'confirmwithdrawal', 'executeprovideroperation', 'executehttp', 'sendrequest'], true);
        if ($context['transaction'] && (
            $network || $this->transportType($type) || $providerEffect
            || ($isFunction && in_array($shortFunction, ['dispatch', 'dispatch_sync', 'dispatch_now', 'event', 'broadcast'], true))
            || (!$isFunction && in_array(strtolower($method), ['dispatch', 'dispatchsync', 'dispatchnow', 'dispatchafterresponse'], true))
        )) {
            $this->add('transaction-side-effect', $node, 'Transaction callbacks are pure database work; network/Redis/queue/event dispatch is prohibited.');
        }
    }

    private function checkWrite(?string $table, Node $node, array $context): void
    {
        if ($context['observer']) {
            $this->add('observer-write', $node, 'Observers must not perform database mutations.');
        }
        if ($context['listener']) {
            $this->add('listener-write', $node, 'Queued listeners must not perform database mutations; use an owned named job.');
        }
        $table = $table !== null ? $this->normalizeTable($table) : null;
        if ($table !== null) {
            $this->checkTable($table, $node, $context);
        }
        if (in_array($context['module'], $this->policy['read_side_modules'], true)
            && ($table === null || in_array($table, $this->policy['financial_tables'], true))) {
            $this->add('read-side-financial-write', $node, 'Read-side modules cannot mutate financial sources; unknown write targets cannot establish artifact ownership.');
        }
        if ($table === 'agent_float_ledger_entries' && $context['module'] !== 'FloatLedger') {
            $this->add('ledger-owner', $node, 'Only FloatLedger may append or mutate a ledger row.');
        }
        if ($context['module'] === 'Routing' && $table !== null && in_array($table, $this->policy['financial_tables'], true)) {
            $this->add('read-side-financial-write', $node, 'Routing returns selections and cannot perform financial writes.');
        }
    }

    private function checkTable(string $table, Node $node, array $context): void
    {
        $table = $this->normalizeTable($table);
        if ($context['module'] !== 'FeatureToggles' && in_array($table, $this->policy['feature_tables'], true)) {
            $this->add('feature-owner', $node, 'Direct feature-table access bypasses FeatureGate.');
        }
        $owner = $this->policy['table_owners'][$table] ?? null;
        if ($owner === null && $context['module'] !== null) {
            $this->add('foreign-table', $node, 'Table ownership is not registered; reconcile its source owner before direct access: ' . $table);
        }
        if ($owner !== null && $context['module'] !== null && $context['module'] !== $owner) {
            $this->add('foreign-table', $node, 'Direct table access bypasses owner contract: ' . $table . ' belongs to ' . $owner);
        }
    }

    private function checkSql(string $sql, Node $node, array $context): void
    {
        preg_match_all('/\b(?:from|join|into|update|table|truncate)\s+(?:only\s+)?((?:"[^"]+"|[a-z_][a-z0-9_]*)(?:\.(?:"[^"]+"|[a-z_][a-z0-9_]*))?)/i', $sql, $matches);
        foreach ($matches[1] as $table) {
            $this->checkTable($table, $node, $context);
        }
        preg_match_all('/\b(?:insert\s+into|update|delete\s+from|truncate(?:\s+table)?)\s+(?:only\s+)?((?:"[^"]+"|[a-z_][a-z0-9_]*)(?:\.(?:"[^"]+"|[a-z_][a-z0-9_]*))?)/i', $sql, $writes);
        foreach ($writes[1] as $table) {
            $this->checkWrite($table, $node, $context);
        }
    }

    /** Named arguments can appear before positional declaration order. */
    private function argument(Expr $call, array $names, int $position): ?Expr
    {
        foreach ($call->args as $argument) {
            if ($argument instanceof Node\Arg && $argument->name !== null
                && in_array(strtolower($argument->name->toString()), $names, true)) {
                return $argument->value;
            }
        }
        $argument = $call->args[$position] ?? null;
        return $argument instanceof Node\Arg && $argument->name === null ? $argument->value : null;
    }

    /**
     * Remove comments and mask string contents before statement/table classification.
     * Recognizes PostgreSQL nested block comments, quoted/dollar literals and quoted
     * identifiers. This is a lexical guard, not a complete SQL grammar validator.
     */
    private function sqlForInspection(string $sql): ?string
    {
        $out = '';
        $length = strlen($sql);
        for ($i = 0; $i < $length;) {
            $pair = substr($sql, $i, 2);
            if ($pair === '--') {
                while ($i < $length && $sql[$i] !== "\n" && $sql[$i] !== "\r") { $i++; }
                $out .= ' ';
            } elseif ($pair === '/*') {
                $depth = 1; $i += 2;
                while ($i < $length && $depth > 0) {
                    $pair = substr($sql, $i, 2);
                    if ($pair === '/*') { $depth++; $i += 2; }
                    elseif ($pair === '*/') { $depth--; $i += 2; }
                    else { $i++; }
                }
                if ($depth !== 0) { return null; }
                $out .= ' ';
            } elseif ($sql[$i] === "'" || $sql[$i] === '"') {
                $quote = $sql[$i]; $start = $i++;
                $escape = $quote === "'" && $start > 0 && in_array($sql[$start - 1], ['e', 'E'], true)
                    && ($start === 1 || !preg_match('/[a-z0-9_]/i', $sql[$start - 2]));
                $closed = false;
                while ($i < $length) {
                    if ($escape && $sql[$i] === '\\') { $i += 2; continue; }
                    if ($sql[$i] === $quote) {
                        if (($sql[$i + 1] ?? '') === $quote) { $i += 2; continue; }
                        $i++; $closed = true; break;
                    }
                    $i++;
                }
                if (!$closed) { return null; }
                $out .= $quote === '"' ? substr($sql, $start, $i - $start) : "' '";
            } elseif ($sql[$i] === '$' && preg_match('/^\$(?:[a-z_][a-z0-9_]*)?\$/i', substr($sql, $i), $match)) {
                $end = strpos($sql, $match[0], $i + strlen($match[0]));
                if ($end === false) { return null; }
                $i = $end + strlen($match[0]); $out .= "' '";
            } else {
                $out .= $sql[$i++];
            }
        }
        return $out;
    }

    private function isTransactionCall(Expr $node, array $context): bool
    {
        if (!$node instanceof Expr\StaticCall && !$node instanceof Expr\MethodCall && !$node instanceof Expr\NullsafeMethodCall) {
            return false;
        }
        $method = strtolower($this->callName($node));
        $type = $this->callReceiver($node, $context)['type'];
        return ($method === 'transaction' && $this->databaseType($type))
            || (str_starts_with($type, 'App\\Kernel\\Financial\\') && in_array($method, ['run', 'execute', 'transaction'], true));
    }

    private function callName(Expr $node): string
    {
        if ($node instanceof Expr\FuncCall) {
            return $node->name instanceof Name ? $this->name($node->name) : '';
        }
        return $node->name instanceof Node\Identifier ? $node->name->toString() : '';
    }

    private function callReceiver(Expr $node, array $context): array
    {
        if ($node instanceof Expr\StaticCall && $node->class instanceof Name) {
            $type = $this->name($node->class);
            if (in_array(strtolower($type), ['self', 'static'], true)) {
                $type = $context['class'] ?? '';
            }
            return ['type' => $type, 'table' => $this->classes[$type]['table'] ?? null];
        }
        if ($node instanceof Expr\MethodCall || $node instanceof Expr\NullsafeMethodCall) {
            return $this->expressionInfo($node->var, $context);
        }
        return ['type' => '', 'table' => null];
    }

    private function expressionInfo(?Node $node, array $context): array
    {
        $empty = ['type' => '', 'table' => null];
        if ($node instanceof Expr\Variable && is_string($node->name)) {
            return $node->name === 'this'
                ? ['type' => $context['class'] ?? '', 'table' => $this->classes[$context['class'] ?? '']['table'] ?? null]
                : ($context['variables'][$node->name] ?? $empty);
        }
        if ($node instanceof Expr\PropertyFetch && $node->var instanceof Expr\Variable
            && $node->var->name === 'this' && $node->name instanceof Node\Identifier) {
            return $context['properties'][$node->name->toString()] ?? $empty;
        }
        if ($node instanceof Expr\New_ && $node->class instanceof Name) {
            $type = $this->name($node->class);
            return ['type' => $type, 'table' => $this->classes[$type]['table'] ?? null];
        }
        if ($node instanceof Expr\StaticCall || $node instanceof Expr\MethodCall || $node instanceof Expr\NullsafeMethodCall) {
            $info = $this->callReceiver($node, $context);
            if (in_array(strtolower($this->callName($node)), ['table', 'from'], true) && $this->databaseType($info['type'])) {
                $info['table'] = $this->literal($node->args[0]->value ?? null);
            }
            return $info;
        }
        return $empty;
    }

    private function typeInfo(?Node $type, array $context): array
    {
        if ($type instanceof Node\NullableType) {
            return $this->typeInfo($type->type, $context);
        }
        if ($type instanceof Name) {
            $name = $this->name($type);
            return ['type' => $name, 'table' => $this->classes[$name]['table'] ?? null];
        }
        return ['type' => '', 'table' => null];
    }

    private function name(Name $name): string
    {
        $resolved = $name->getAttribute('resolvedName');
        return ltrim(($resolved instanceof Name ? $resolved : $name)->toString(), '\\');
    }

    private function moduleOf(string $name): ?string
    {
        return preg_match('~^App\\\\Modules\\\\([^\\\\]+)(?:\\\\|$)~', $name, $matches) ? $matches[1] : null;
    }

    private function eloquentType(string $type): bool
    {
        return $type === 'Illuminate\\Database\\Eloquent\\Model'
            || str_contains($type, '\\Infrastructure\\Eloquent\\')
            || ($this->classes[$type]['eloquent'] ?? false);
    }

    private function databaseType(string $type): bool
    {
        return $type === 'DB' || $type === 'Illuminate\\Support\\Facades\\DB'
            || str_starts_with($type, 'Illuminate\\Database\\') || $type === 'PDO' || $type === 'PDOStatement'
            || $this->eloquentType($type);
    }

    private function networkType(string $type): bool
    {
        foreach (['Illuminate\\Support\\Facades\\Http', 'Illuminate\\Http\\Client\\', 'GuzzleHttp\\',
            'Psr\\Http\\Client\\', 'Symfony\\Contracts\\HttpClient\\', 'Symfony\\Component\\HttpClient\\',
            'Illuminate\\Support\\Facades\\Redis', 'Illuminate\\Redis\\', 'Predis\\', 'Redis'] as $prefix) {
            if ($type === $prefix || str_starts_with($type, rtrim($prefix, '\\') . '\\')) {
                return true;
            }
        }
        return in_array($type, ['Http', 'Redis'], true);
    }

    private function transportType(string $type): bool
    {
        foreach (['Illuminate\\Support\\Facades\\Queue', 'Illuminate\\Support\\Facades\\Bus',
            'Illuminate\\Support\\Facades\\Event', 'Illuminate\\Support\\Facades\\Notification',
            'Illuminate\\Support\\Facades\\Mail', 'Illuminate\\Contracts\\Bus\\',
            'Illuminate\\Contracts\\Queue\\', 'Illuminate\\Contracts\\Events\\',
            'App\\Modules\\Notifications\\', 'App\\Modules\\Telegram\\',
            'App\\Modules\\Realtime\\'] as $prefix) {
            if ($type === $prefix || str_starts_with($type, rtrim($prefix, '\\') . '\\')) {
                return true;
            }
        }
        return in_array($type, ['Queue', 'Bus', 'Event', 'Notification', 'Mail'], true);
    }

    private function sideEffectFunction(string $name): bool
    {
        return str_starts_with($name, 'curl_') || in_array($name, [
            'file_get_contents', 'file_put_contents', 'fopen', 'fsockopen', 'pfsockopen',
            'stream_socket_client', 'socket_connect', 'exec', 'shell_exec', 'system', 'passthru', 'proc_open',
        ], true);
    }

    private function literal(?Node $node): ?string
    {
        return $node instanceof Scalar\String_ ? $node->value : null;
    }

    private function normalizeTable(string $table): string
    {
        $table = preg_split('/\s+(?:as\s+)?/i', trim($table))[0] ?? $table;
        $parts = explode('.', str_replace(['"', '`'], '', $table));
        return strtolower(end($parts));
    }

    private function add(string $rule, Node|int $node, string $message): void
    {
        $this->violations[] = [
            'rule' => $rule,
            'file' => $this->file,
            'line' => is_int($node) ? $node : max(1, $node->getStartLine()),
            'message' => $message,
        ];
    }
}
