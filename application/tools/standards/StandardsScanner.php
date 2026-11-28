<?php

declare(strict_types=1);

namespace LalaPay\Standards;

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
 * AST checks for DS-B3/B9/B17/B24 and backend/02 section 7, backend/11 section 4.
 * Never executes application input. Inference is native types plus local assignments;
 * dynamic dispatch, PHPDoc-only types and interprocedural data flow need review.
 * This tool defines no financial transaction callback/module whitelist.
 */
final class StandardsScanner
{
    /** @var array<string,array{parent:string,properties:array<string,Node>,constants:array<string,Expr>}> */
    private array $classes = [];
    /** @var list<array{rule:string,file:string,line:int,message:string}> */
    private array $violations = [];
    private string $file = '';

    /** @return list<array{rule:string,file:string,line:int,message:string}> */
    public function inspectSource(string $path, string $source): array
    {
        $this->classes = [];
        return $this->inspect($path, $source);
    }

    /**
     * In-memory multi-file fixture entry point; source indexing precedes inspection.
     * @param array<string,string> $sources
     * @return list<array{rule:string,file:string,line:int,message:string}>
     */
    public function inspectSources(array $sources): array
    {
        $this->classes = [];
        ksort($sources);
        foreach ($sources as $path => $source) {
            $this->file = ltrim(str_replace('\\', '/', $path), '/');
            try {
                $this->index($this->parse($source));
            } catch (Error) {
                // Each malformed source gets its own diagnostic in the second pass.
            }
        }
        $result = [];
        foreach ($sources as $path => $source) {
            array_push($result, ...$this->inspect($path, $source));
        }
        return $result;
    }

    /** @return list<array{rule:string,file:string,line:int,message:string}> */
    public function inspectRoot(string $root): array
    {
        $resolved = realpath($root);
        if ($resolved === false || !is_dir($resolved)) {
            throw new \InvalidArgumentException('Application root does not exist.');
        }
        $root = rtrim(str_replace('\\', '/', $resolved), '/');
        $sources = [];
        foreach (['app', 'config', 'routes', 'bootstrap', 'public'] as $directory) {
            $base = $root . '/' . $directory;
            if (!is_dir($base)) {
                continue;
            }
            if (is_link($base)) {
                throw new \RuntimeException('Refusing linked production directory: ' . $directory);
            }
            $filter = new \RecursiveCallbackFilterIterator(
                new \RecursiveDirectoryIterator($base, \FilesystemIterator::SKIP_DOTS),
                static fn (\SplFileInfo $entry): bool => !$entry->isLink()
                    && !in_array($entry->getFilename(), ['vendor', 'tests'], true)
                    && str_replace('\\', '/', $entry->getPathname()) !== $root . '/bootstrap/cache',
            );
            foreach (new \RecursiveIteratorIterator($filter) as $entry) {
                if (!$entry->isFile() || strtolower($entry->getExtension()) !== 'php') {
                    continue;
                }
                $absolute = str_replace('\\', '/', $entry->getPathname());
                $sources[substr($absolute, strlen($root) + 1)] = $this->read($absolute);
            }
        }
        if (is_link($root . '/artisan')) {
            throw new \RuntimeException('Refusing linked artisan entry point.');
        }
        if (is_file($root . '/artisan')) {
            $sources['artisan'] = $this->read($root . '/artisan');
        }
        return $this->inspectSources($sources);
    }

    private function read(string $path): string
    {
        $source = file_get_contents($path);
        if ($source === false) {
            throw new \RuntimeException('Cannot read standards input: ' . $path);
        }
        return $source;
    }

    /** @return list<Node> */
    private function parse(string $source): array
    {
        $nodes = (new ParserFactory())->createForNewestSupportedVersion()->parse($source) ?? [];
        $resolver = new NodeTraverser(new NameResolver(null, ['preserveOriginalNames' => true]));
        return $resolver->traverse($nodes);
    }

    private function index(array $nodes): void
    {
        foreach ($nodes as $node) {
            if (!$node instanceof Node) {
                continue;
            }
            if ($node instanceof Stmt\Class_) {
                $properties = $constants = [];
                foreach ($node->getProperties() as $declaration) {
                    foreach ($declaration->props as $property) {
                        $properties[$property->name->toString()] = $property;
                    }
                }
                foreach ($node->getConstants() as $declaration) {
                    foreach ($declaration->consts as $constant) {
                        $constants[$constant->name->toString()] = $constant->value;
                    }
                }
                $this->classes[strtolower($this->className($node))] = [
                    'parent' => $node->extends?->toString() ?? '',
                    'properties' => $properties, 'constants' => $constants,
                ];
            }
            foreach ($node->getSubNodeNames() as $key) {
                $value = $node->$key;
                $this->index($value instanceof Node ? [$value] : (is_array($value) ? $value : []));
            }
        }
    }

    private function inspect(string $path, string $source): array
    {
        $this->file = ltrim(str_replace('\\', '/', $path), '/');
        $this->violations = [];
        try {
            $nodes = $this->parse($source);
        } catch (Error $error) {
            $this->add('parse-error', max(1, $error->getStartLine()), 'PHP parse failed: ' . $error->getRawMessage());
            return $this->violations;
        }
        $this->index($nodes);
        $first = null;
        foreach ($nodes as $node) {
            if ($node instanceof Stmt\Nop) {
                continue;
            }
            if ($node instanceof Stmt\InlineHTML && preg_match('/^#![^\r\n]*\r?\n$/D', $node->value)) {
                continue; // PHP CLI shebang is allowed before its opening tag.
            }
            $first = $node;
            break;
        }
        $strict = false;
        if ($first instanceof Stmt\Declare_ && $first->stmts === null) {
            foreach ($first->declares as $item) {
                $strict = $strict || ($item->key->toString() === 'strict_types'
                    && $item->value instanceof Scalar\Int_ && $item->value->value === 1);
            }
        }
        if (!$strict) {
            $this->add('strict-types', $first ?? 1, 'DS-B24: production PHP must begin with declare(strict_types=1).');
        }
        $context = ['class' => '', 'variables' => [], 'properties' => []];
        $this->walkList($nodes, $context);
        $unique = [];
        foreach ($this->violations as $violation) {
            $unique[$violation['rule'] . ':' . $violation['line'] . ':' . $violation['message']] = $violation;
        }
        $result = array_values($unique);
        usort($result, static fn (array $a, array $b): int =>
            [$a['line'], $a['rule'], $a['message']] <=> [$b['line'], $b['rule'], $b['message']]);
        return $result;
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
        if ($node instanceof Stmt\ClassLike) {
            $inner = ['class' => $this->className($node), 'variables' => [], 'properties' => []];
            if ($node instanceof Stmt\Class_) {
                if ($this->isModel($inner['class'])) {
                    $guarded = $this->property($inner['class'], 'guarded');
                    if ($guarded === null || !$this->allGuarded($guarded->default)) {
                        $this->add('model-guarded', $this->classes[strtolower($inner['class'])]['properties']['guarded'] ?? $node,
                            "DS-B3/backend/02: Eloquent models need explicit guarded=['*'], locally or in an indexed application base model.");
                    }
                    $fillable = $this->property($inner['class'], 'fillable');
                    if ($fillable !== null && !$this->emptyArray($fillable->default)) {
                        $this->add('model-fillable', $this->classes[strtolower($inner['class'])]['properties']['fillable'] ?? $node,
                            'backend/02: nonempty or dynamic fillable bypasses guarded=[*]; use explicit DTO-to-attribute mapping.');
                    }
                }
                foreach ($node->getProperties() as $property) {
                    foreach ($property->props as $item) {
                        $inner['properties'][$item->name->toString()] = ['type' => $this->nativeType($property->type), 'input' => false, 'sql' => null];
                    }
                    if ($this->isMoneyClass($inner['class']) && $this->hasFloat($property->type)) {
                        $this->add('money-float-signature', $property, 'DS-B9/backend/11: Money/Rate/Percent cannot expose float property types.');
                    }
                }
                foreach ($node->getMethods() as $method) {
                    if (strtolower($method->name->toString()) === '__construct') {
                        foreach ($method->params as $parameter) {
                            if ($parameter->flags !== 0 && is_string($parameter->var->name)) {
                                $inner['properties'][$parameter->var->name] = [
                                    'type' => $this->nativeType($parameter->type), 'input' => false, 'sql' => null,
                                ];
                            }
                        }
                    }
                }
            }
            $this->children($node, $inner);
            return;
        }
        if ($node instanceof Stmt\ClassMethod || $node instanceof Stmt\Function_
            || $node instanceof Expr\Closure || $node instanceof Expr\ArrowFunction) {
            $inner = $context;
            if ($node instanceof Stmt\ClassMethod || $node instanceof Stmt\Function_) {
                $inner['variables'] = [];
            }
            $money = $this->isMoneyClass($inner['class']);
            foreach ($node->params as $parameter) {
                if (is_string($parameter->var->name)) {
                    $inner['variables'][$parameter->var->name] = [
                        'type' => $this->nativeType($parameter->type), 'input' => false, 'sql' => null,
                    ];
                }
                if ($this->hasFloat($parameter->type) && ($money || $this->hasMoneyType($parameter->type))) {
                    $this->add('money-float-signature', $parameter, 'DS-B9/backend/11: Money/Rate/Percent signatures cannot accept float, nullable float or float unions.');
                }
            }
            if ($this->hasFloat($node->returnType) && ($money || $this->hasMoneyType($node->returnType))) {
                $this->add('money-float-signature', $node, 'DS-B9/backend/11: Money/Rate/Percent signatures cannot return float, nullable float or float unions.');
            }
            $this->children($node, $inner);
            return;
        }
        if ($node instanceof Expr\Assign) {
            $info = $this->info($node->expr, $context);
            if ($node->var instanceof Expr\Variable && is_string($node->var->name)) {
                $context['variables'][$node->var->name] = $info;
            } elseif ($node->var instanceof Expr\PropertyFetch && $node->var->name instanceof Node\Identifier) {
                $receiver = $this->info($node->var->var, $context);
                $name = $node->var->name->toString();
                if ($this->isModel($receiver['type'])
                    && (($name === 'guarded' && !$this->allGuarded($node->expr))
                        || ($name === 'fillable' && !$this->emptyArray($node->expr)))) {
                    $this->add('model-guard-mutation', $node, 'DS-B3/backend/02: runtime guard/fillable mutation weakens explicit mass-assignment protection.');
                }
                if ($node->var->var instanceof Expr\Variable && $node->var->var->name === 'this') {
                    $context['properties'][$name] = $info;
                }
            }
        }
        if ($node instanceof Expr\AssignOp || $node instanceof Expr\PreInc || $node instanceof Expr\PostInc
            || $node instanceof Expr\PreDec || $node instanceof Expr\PostDec) {
            // A local mutation must invalidate an earlier literal SQL value.
            $info = $this->info($node->var, $context);
            $info['sql'] = null;
            if ($node instanceof Expr\AssignOp) {
                $info['input'] = $info['input'] || $this->info($node->expr, $context)['input'];
            }
            if ($node->var instanceof Expr\Variable && is_string($node->var->name)) {
                $context['variables'][$node->var->name] = $info;
            } elseif ($node->var instanceof Expr\PropertyFetch && $node->var->var instanceof Expr\Variable
                && $node->var->var->name === 'this' && $node->var->name instanceof Node\Identifier) {
                $context['properties'][$node->var->name->toString()] = $info;
            }
        }
        if ($node instanceof Stmt\If_) {
            $this->walk($node->cond, $context);
            $branches = [$context]; // Include the untaken path, even when conservative.
            foreach ([$node, ...$node->elseifs, ...($node->else ? [$node->else] : [])] as $branch) {
                $copy = $context;
                if ($branch instanceof Stmt\ElseIf_) {
                    $this->walk($branch->cond, $copy);
                }
                $this->walkList($branch->stmts, $copy);
                $branches[] = $copy;
            }
            foreach ($branches as $branch) {
                foreach ($branch['variables'] as $name => $info) {
                    $existing = $context['variables'][$name] ?? $this->unknown();
                    $context['variables'][$name] = [
                        'type' => $existing['type'] ?: $info['type'],
                        'input' => $existing['input'] || $info['input'],
                        'sql' => $existing['sql'] === $info['sql'] ? $info['sql'] : null,
                    ];
                }
            }
            return;
        }
        if ($node instanceof Expr\StaticCall || $node instanceof Expr\MethodCall || $node instanceof Expr\NullsafeMethodCall) {
            $method = $node->name instanceof Node\Identifier ? strtolower($node->name->toString()) : '';
            $receiver = $node instanceof Expr\StaticCall
                ? ['type' => $node->class instanceof Name ? $this->resolveClass($node->class->toString(), $context) : '', 'input' => false, 'sql' => null]
                : $this->info($node->var, $context);
            $type = $receiver['type'];
            $database = $this->isDatabase($type) || $this->isModel($type);
            $raw = ['raw','select','selectone','selectresultsets','scalar','statement','affectingstatement','insert','update','delete','unprepared','cursor'];
            $builderRaw = ['selectraw','fromraw','whereraw','orwhereraw','havingraw','orhavingraw','orderbyraw','groupbyraw'];
            $isRaw = ($database && in_array($method, $builderRaw, true))
                || ($this->isConnection($type) && in_array($method, $raw, true))
                || (strtolower($type) === 'pdo' && in_array($method, ['query','exec','prepare'], true));
            if ($isRaw) {
                if (!$this->sanctionedSqlLocation()) {
                    $this->add('raw-sql-location', $node,
                        'backend/02 section 7: raw SQL belongs in module Infrastructure/Repositories or Kernel/Financial, not wiring/providers/other layers.');
                }
                $argument = $this->sqlArgument($node->args);
                if (!$argument instanceof Node\Arg || $argument->unpack
                    || $this->info($argument->value, $context)['sql'] === null) {
                    $this->add('sql-literal-bindings', $node,
                        'DS-B17: SQL must be literal text (or locally resolved literal/constant) with values supplied separately as bindings; concatenated/interpolated/unknown SQL is rejected.');
                }
            }
            if ($this->isModel($type)) {
                if ($method === 'unguarded' || ($method === 'unguard' && !(($node->args[0]->value ?? null) instanceof Expr\ConstFetch && strtolower($node->args[0]->value->name->toString()) === 'false'))) {
                    $this->add('model-guard-mutation', $node, 'DS-B3/backend/02: global or callback-based Eloquent unguarding bypasses explicit guarded=[*].');
                }
                if (($method === 'guard' && !$this->allGuarded($node->args[0]->value ?? null))
                    || (in_array($method, ['fillable','mergefillable'], true) && !$this->emptyArray($node->args[0]->value ?? null))) {
                    $this->add('model-guard-mutation', $node, 'DS-B3/backend/02: Eloquent guard/fillable calls must not broaden mass assignment.');
                }
            }
            $massAssignment = $this->isModel($type) || strtolower($type) === 'illuminate\\database\\eloquent\\builder';
            if ($massAssignment && in_array($method, [
                'create','createquietly','forcecreate','forcecreatequietly','update','updatequietly','fill','forcefill',
                'firstorcreate','updateorcreate','firstornew','newinstance','make','insert','upsert',
            ], true)) {
                foreach ($node->args as $argument) {
                    if ($argument instanceof Node\Arg && $this->info($argument->value, $context)['input']) {
                        $this->add('request-all-model', $argument, 'DS-B3: request->all() data cannot enter model mass assignment; validate and map an explicit DTO/field allowlist.');
                    }
                }
            }
        }
        if ($node instanceof Expr\New_ && $this->isModel($this->info($node, $context)['type'])) {
            foreach ($node->args as $argument) {
                if ($argument instanceof Node\Arg && $this->info($argument->value, $context)['input']) {
                    $this->add('request-all-model', $argument, 'DS-B3: request->all() data cannot enter an Eloquent constructor.');
                }
            }
        }
        $this->children($node, $context);
    }

    private function children(Node $node, array &$context): void
    {
        foreach ($node->getSubNodeNames() as $key) {
            $value = $node->$key;
            if ($value instanceof Node) {
                $this->walk($value, $context);
            } elseif (is_array($value)) {
                $this->walkList($value, $context);
            }
        }
    }

    /** @return array{type:string,input:bool,sql:?string} */
    private function info(Node $node, array $context): array
    {
        $info = $this->unknown();
        if ($node instanceof Scalar\String_) {
            $info['sql'] = $node->value;
        } elseif ($node instanceof Expr\Variable && is_string($node->name)) {
            $info = $node->name === 'this'
                ? ['type' => $context['class'], 'input' => false, 'sql' => null]
                : ($context['variables'][$node->name] ?? $info);
        } elseif ($node instanceof Expr\PropertyFetch && $node->var instanceof Expr\Variable
            && $node->var->name === 'this' && $node->name instanceof Node\Identifier) {
            $info = $context['properties'][$node->name->toString()] ?? $info;
        } elseif ($node instanceof Expr\ClassConstFetch && $node->class instanceof Name && $node->name instanceof Node\Identifier) {
            $class = $this->resolveClass($node->class->toString(), $context);
            $value = $this->classes[strtolower($class)]['constants'][$node->name->toString()] ?? null;
            if ($value instanceof Scalar\String_) {
                $info['sql'] = $value->value;
            }
        } elseif ($node instanceof Expr\New_) {
            $info['type'] = $node->class instanceof Name ? $node->class->toString()
                : ($node->class instanceof Stmt\Class_ ? $this->className($node->class) : '');
        } elseif ($node instanceof Expr\FuncCall && $node->name instanceof Name) {
            $function = strtolower(ltrim($node->name->toString(), '\\'));
            if ($function === 'request') {
                $info['type'] = 'Illuminate\\Http\\Request';
            } elseif (in_array($function, ['app','resolve'], true)) {
                $argument = $node->args[0]->value ?? null;
                if ($argument instanceof Expr\ClassConstFetch && $argument->class instanceof Name) {
                    $info['type'] = $argument->class->toString();
                } elseif ($argument instanceof Scalar\String_ && in_array($argument->value, ['db','db.connection'], true)) {
                    $info['type'] = $argument->value === 'db' ? 'Illuminate\\Database\\DatabaseManager' : 'Illuminate\\Database\\ConnectionInterface';
                }
            }
        } elseif ($node instanceof Expr\MethodCall || $node instanceof Expr\NullsafeMethodCall || $node instanceof Expr\StaticCall) {
            $receiver = $node instanceof Expr\StaticCall
                ? ['type' => $node->class instanceof Name ? $this->resolveClass($node->class->toString(), $context) : '', 'input' => false, 'sql' => null]
                : $this->info($node->var, $context);
            $method = $node->name instanceof Node\Identifier ? strtolower($node->name->toString()) : '';
            if ($this->isRequest($receiver['type']) && $method === 'all') {
                $info['input'] = true;
            }
            if ($this->isConnection($receiver['type'])) {
                if ($method === 'connection') {
                    $info['type'] = 'Illuminate\\Database\\ConnectionInterface';
                } elseif ($method === 'table' || $method === 'query') {
                    $info['type'] = 'Illuminate\\Database\\Query\\Builder';
                } elseif ($method === 'getpdo' || $method === 'getreadpdo') {
                    $info['type'] = 'PDO';
                }
            } elseif ($this->isModel($receiver['type'])) {
                $info['type'] = in_array($method, ['query','newquery','where','whereraw','with'], true)
                    ? 'Illuminate\\Database\\Eloquent\\Builder' : $receiver['type'];
            } elseif ($this->isDatabase($receiver['type'])) {
                $info['type'] = $receiver['type'];
            }
        }
        // Propagate raw-input aliases through arrays/unpacks/wrappers. SQL safe-ness does not propagate this way.
        foreach ($node->getSubNodeNames() as $key) {
            $value = $node->$key;
            foreach ($value instanceof Node ? [$value] : (is_array($value) ? $value : []) as $child) {
                if ($child instanceof Node && $this->info($child, $context)['input']) {
                    $info['input'] = true;
                }
            }
        }
        return $info;
    }

    private function unknown(): array
    {
        return ['type' => '', 'input' => false, 'sql' => null];
    }

    private function className(Stmt\ClassLike $node): string
    {
        return isset($node->namespacedName) ? $node->namespacedName->toString()
            : ($node->name?->toString() ?? '@anonymous:' . $this->file . ':' . $node->getStartLine());
    }

    private function resolveClass(string $class, array $context): string
    {
        return in_array(strtolower($class), ['self','static'], true) ? $context['class'] : ltrim($class, '\\');
    }

    private function property(string $class, string $name): ?Node
    {
        $visited = [];
        while ($class !== '' && !isset($visited[strtolower($class)])) {
            $visited[strtolower($class)] = true;
            $metadata = $this->classes[strtolower($class)] ?? null;
            if ($metadata === null) {
                return null;
            }
            if (isset($metadata['properties'][$name])) {
                return $metadata['properties'][$name];
            }
            $class = $metadata['parent'];
        }
        return null;
    }

    private function extendsAny(string $class, array $parents): bool
    {
        $class = strtolower(ltrim($class, '\\'));
        $visited = [];
        while ($class !== '' && !isset($visited[$class])) {
            if (in_array($class, $parents, true)) {
                return true;
            }
            $visited[$class] = true;
            $class = strtolower($this->classes[$class]['parent'] ?? '');
        }
        return false;
    }

    private function isModel(string $class): bool
    {
        return $this->extendsAny($class, [
            'illuminate\\database\\eloquent\\model', 'illuminate\\foundation\\auth\\user',
            'illuminate\\database\\eloquent\\relations\\pivot', 'illuminate\\database\\eloquent\\relations\\morphpivot',
        ]);
    }

    private function isRequest(string $class): bool
    {
        return $this->extendsAny($class, ['illuminate\\http\\request', 'illuminate\\foundation\\http\\formrequest']);
    }

    private function isConnection(string $class): bool
    {
        return $this->extendsAny($class, [
            'illuminate\\support\\facades\\db', 'illuminate\\database\\databasemanager',
            'illuminate\\database\\connection', 'illuminate\\database\\connectioninterface',
            'illuminate\\database\\postgresconnection', 'illuminate\\database\\mysqlconnection',
            'illuminate\\database\\sqliteconnection', 'illuminate\\database\\sqlserverconnection',
        ]);
    }

    private function isDatabase(string $class): bool
    {
        return $this->isConnection($class)
            || in_array(strtolower($class), ['illuminate\\database\\query\\builder', 'illuminate\\database\\eloquent\\builder'], true);
    }

    private function isMoneyClass(string $class): bool
    {
        $short = substr(strrchr('\\' . $class, '\\'), 1);
        return in_array(strtolower($short), ['money','rate','percent'], true);
    }

    private function nativeType(?Node $type): string
    {
        if ($type instanceof Node\NullableType) {
            return $this->nativeType($type->type);
        }
        if ($type instanceof Node\UnionType || $type instanceof Node\IntersectionType) {
            foreach ($type->types as $member) {
                $candidate = $this->nativeType($member);
                if ($candidate !== '') {
                    return $candidate;
                }
            }
        }
        return $type instanceof Name ? $type->toString() : '';
    }

    private function hasFloat(?Node $type): bool
    {
        if ($type instanceof Node\Identifier) {
            return strtolower($type->toString()) === 'float';
        }
        if ($type instanceof Node\NullableType) {
            return $this->hasFloat($type->type);
        }
        if ($type instanceof Node\UnionType || $type instanceof Node\IntersectionType) {
            foreach ($type->types as $member) {
                if ($this->hasFloat($member)) {
                    return true;
                }
            }
        }
        return false;
    }

    private function hasMoneyType(?Node $type): bool
    {
        if ($type instanceof Name) {
            return $this->isMoneyClass($type->toString());
        }
        if ($type instanceof Node\NullableType) {
            return $this->hasMoneyType($type->type);
        }
        if ($type instanceof Node\UnionType || $type instanceof Node\IntersectionType) {
            foreach ($type->types as $member) {
                if ($this->hasMoneyType($member)) {
                    return true;
                }
            }
        }
        return false;
    }

    private function allGuarded(?Node $value): bool
    {
        return $value instanceof Expr\Array_ && count($value->items) === 1
            && $value->items[0] !== null && !$value->items[0]->unpack && $value->items[0]->key === null
            && $value->items[0]->value instanceof Scalar\String_ && $value->items[0]->value->value === '*';
    }

    private function emptyArray(?Node $value): bool
    {
        return $value instanceof Expr\Array_ && $value->items === [];
    }

    /** @param array<Node\Arg|Node\VariadicPlaceholder> $arguments */
    private function sqlArgument(array $arguments): ?Node\Arg
    {
        foreach ($arguments as $argument) {
            if ($argument instanceof Node\Arg && $argument->name !== null
                && in_array(strtolower($argument->name->toString()), ['query','expression','sql','value','statement'], true)) {
                return $argument;
            }
        }
        $first = $arguments[0] ?? null;
        return $first instanceof Node\Arg && $first->name === null ? $first : null;
    }

    private function sanctionedSqlLocation(): bool
    {
        return (bool) preg_match('~^app/Modules/[^/]+/Infrastructure/Repositories/~', $this->file)
            || str_starts_with($this->file, 'app/Kernel/Financial/');
    }

    private function add(string $rule, Node|int $node, string $message): void
    {
        $this->violations[] = [
            'rule' => $rule, 'file' => $this->file,
            'line' => is_int($node) ? max(1, $node) : max(1, $node->getStartLine()),
            'message' => $message,
        ];
    }
}
