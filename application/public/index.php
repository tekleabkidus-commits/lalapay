<?php

declare(strict_types=1);

use Illuminate\Foundation\Application;
use Illuminate\Http\Request;

define('LARAVEL_START', microtime(true));

$maintenance = __DIR__.'/../storage/framework/maintenance.php';
$hasPrerender = is_file($maintenance);
// A bootable application handles maintenance through its correlated API renderer.
// Keep startup output separate so a failed dependency load cannot prefix the native outage page.
if ($hasPrerender) { ob_start(); }
try {
    require __DIR__.'/../vendor/autoload.php';
    /** @var Application $app */
    $app = require_once __DIR__.'/../bootstrap/app.php';
    $request = Request::capture();
} catch (Throwable $error) {
    if ($hasPrerender) {
        $startupOutput = ob_get_clean();
        if (is_file($maintenance)) { require $maintenance; }
        // The native artifact returned without serving this request.
        echo $startupOutput;
    }
    throw $error;
}
if ($hasPrerender) { ob_end_flush(); }

try {
    $app->handleRequest($request);
} finally {
    // Sending a response can throw before Laravel calls Kernel::terminate().
    App\Kernel\Http\TenantHttpKernel::releaseRequestScope($request);
}
