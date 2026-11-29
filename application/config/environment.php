<?php

declare(strict_types=1);

use Illuminate\Support\Env;

// A cached dotenv-only boot has no live selector. An explicit null or empty
// selector is still an input and must never admit an unrelated cached plane.
return Env::getRepository()->has('APP_ENV') ? ['plane' => env('APP_ENV')] : [];
