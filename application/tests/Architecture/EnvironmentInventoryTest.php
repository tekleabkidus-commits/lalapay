<?php

declare(strict_types=1);

namespace Tests\Architecture;

use PhpParser\Node;
use PhpParser\NodeFinder;
use PhpParser\ParserFactory;
use PHPUnit\Framework\TestCase;

final class EnvironmentInventoryTest extends TestCase
{
    public function test_every_actual_config_environment_input_has_an_owned_inventory_entry(): void
    {
        $root = dirname(__DIR__, 2);
        $registry = json_decode(file_get_contents($root.'/docs/governance/environment-variables.json'), true, 512, JSON_THROW_ON_ERROR);
        $parser = (new ParserFactory())->createForNewestSupportedVersion();
        $finder = new NodeFinder();
        $used = [];
        foreach (new \RecursiveIteratorIterator(new \RecursiveDirectoryIterator($root.'/config', \FilesystemIterator::SKIP_DOTS)) as $path) {
            if ($path->getExtension() !== 'php') { continue; }
            $calls = $finder->findInstanceOf($parser->parse(file_get_contents($path->getPathname())) ?? [], Node\Expr\FuncCall::class);
            foreach ($calls as $call) {
                if (!$call->name instanceof Node\Name || strtolower($call->name->toString()) !== 'env') { continue; }
                self::assertInstanceOf(Node\Scalar\String_::class, $call->args[0]->value, 'Config inputs must have explicit inventoried names.');
                $used[] = $call->args[0]->value->value;
            }
        }
        $used = array_values(array_unique($used)); sort($used);
        $documented = array_keys($registry['variables']); sort($documented);
        self::assertSame($used, $documented);
        foreach ($registry['variables'] as $row) {
            foreach (['owner', 'purpose', 'required', 'type', 'classification', 'validation', 'state'] as $field) {
                self::assertIsString($row[$field]); self::assertNotSame('', $row[$field]);
            }
        }
        self::assertFileExists($root.'/.env.example', 'The public example is a required test/package input.');
        $exampleLines = file($root.'/.env.example', FILE_IGNORE_NEW_LINES | FILE_SKIP_EMPTY_LINES);
        self::assertIsArray($exampleLines);
        foreach ($exampleLines as $line) {
            if (str_starts_with($line, '#')) { continue; }
            [$name, $example] = explode('=', $line, 2);
            self::assertArrayHasKey($name, $registry['variables']);
            self::assertSame($registry['variables'][$name]['example'], $example);
        }
    }
}
