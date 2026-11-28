<?php

declare(strict_types=1);

return [
    'name' => 'LalaPay', 'env' => env('APP_ENV','local'), 'debug' => false,
    'url' => env('APP_URL','http://localhost'), 'timezone' => 'UTC',
    'locale' => 'en', 'fallback_locale' => 'en',
    'cipher' => 'AES-256-CBC', 'key' => null, 'previous_keys' => [],
    'maintenance' => ['driver' => 'file'],
];
