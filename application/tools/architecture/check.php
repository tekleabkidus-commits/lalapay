<?php

declare(strict_types=1);

use LalaPay\Architecture\ArchitectureScanner;

$root = $argv[1] ?? dirname(__DIR__, 2);
$autoload = $argv[2] ?? rtrim($root, '/\\') . '/vendor/autoload.php';
if (!is_file($autoload)) {
    fwrite(STDERR, "Composer autoload missing; install locked dev dependencies.\n");
    exit(2);
}
require $autoload;
require_once __DIR__ . '/ArchitectureScanner.php';
try {
    $scanner = new ArchitectureScanner(require __DIR__ . '/policy.php');
    $violations = $scanner->inspectRoot($root);
    echo json_encode(['tool' => 'lalapay-architecture', 'policy' => 'proposed-e0.02-1.0.1', 'root' => realpath($root), 'violations' => $violations], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR) . PHP_EOL;
    exit($violations === [] ? 0 : 1);
} catch (Throwable $error) {
    fwrite(STDERR, "Architecture scanner could not complete: " . $error->getMessage() . PHP_EOL);
    exit(2);
}

