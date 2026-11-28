<?php
declare(strict_types=1);
use LalaPay\Standards\StandardsScanner;
$root = $argv[1] ?? dirname(__DIR__, 2);
if (!is_file($root . '/vendor/autoload.php')) {
    fwrite(STDERR, "Application root with installed Composer dependencies required.\n");
    exit(2);
}
require $root . '/vendor/autoload.php';
require_once __DIR__ . '/StandardsScanner.php';
try {
    $violations = (new StandardsScanner())->inspectRoot($root);
    echo json_encode(['tool'=>'lalapay-source-standards', 'version'=>'e0.02-checkpoint-1', 'root'=>realpath($root),
        'scope'=>'Production app/config/routes/bootstrap/public/artisan; generated bootstrap cache, vendor and tests excluded.',
        'limitations'=>['AST/native types and local flow only; dynamic dispatch and interprocedural behavior require review.',
            'Literal SQL syntax is enforced; this is not a whole-program or full SQL grammar/injection proof.',
            'No financial callback module whitelist is introduced.'],
        'violations'=>$violations], JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_THROW_ON_ERROR) . PHP_EOL;
    exit($violations === [] ? 0 : 1);
} catch (Throwable $error) {
    fwrite(STDERR, "Standards scan incomplete: " . $error->getMessage() . PHP_EOL);
    exit(2);
}
