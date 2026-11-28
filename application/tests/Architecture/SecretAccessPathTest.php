<?php

declare(strict_types=1);

namespace Tests\Architecture;

use LalaPay\Architecture\ArchitectureScanner;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;

final class SecretAccessPathTest extends TestCase
{
    #[DataProvider('storeTypes')]
    public function test_registered_store_read_outside_resolver_is_rejected(string $class): void
    {
        $source = '<?php declare(strict_types=1); namespace App\\Modules\\SystemHealth\\Application; '
            .'use '.$class.' as Adapter; function probe(Adapter $store, $ref): void { $store->read($ref); }';
        $scanner = new ArchitectureScanner(require dirname(__DIR__, 2).'/tools/architecture/policy.php');
        $diagnostics = $scanner->inspectSource('app/Modules/SystemHealth/Application/Probe.php', $source);
        self::assertContains('secret-access-path', array_column($diagnostics, 'rule'));
    }

    public static function storeTypes(): iterable
    {
        foreach (['App\\Kernel\\Secrets\\SecretStore', 'App\\Kernel\\Secrets\\InMemoryLocalSecretStore', 'App\\Kernel\\Secrets\\UnavailableSecretStore'] as $type) {
            yield $type.' canonical' => [$type];
            yield $type.' lowercase' => [strtolower($type)];
            yield $type.' uppercase' => [strtoupper($type)];
        }
    }

    public function test_audited_resolver_and_ordinary_file_reader_are_allowed(): void
    {
        $scanner = new ArchitectureScanner(require dirname(__DIR__, 2).'/tools/architecture/policy.php');
        self::assertSame([], $scanner->inspectSource('app/Kernel/Secrets/SecretResolver.php',
            '<?php declare(strict_types=1); namespace App\\Kernel\\Secrets; function probe(SecretStore $store, $ref): void { $store->read($ref); }'));
        self::assertSame([], $scanner->inspectSource('app/Kernel/Files/Reader.php',
            '<?php declare(strict_types=1); namespace App\\Kernel\\Files; function probe(FileReader $file): void { $file->read(); }'));
        self::assertSame([], $scanner->inspectSource('app/Kernel/Secrets/SecretResolver.php',
            '<?php declare(strict_types=1); namespace App\\Kernel\\Secrets; function probe(secretstore $store, $ref): void { $store->read($ref); }'));
        self::assertSame([], $scanner->inspectSource('app/Kernel/Files/Reader.php',
            '<?php declare(strict_types=1); namespace App\\Kernel\\Files; function probe(FILEREADER $file): void { $file->read(); }'));
    }
}
