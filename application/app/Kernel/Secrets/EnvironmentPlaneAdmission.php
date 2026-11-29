<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

use Illuminate\Foundation\Application;

final class EnvironmentPlaneAdmission
{
    public static function check(Application $app): void
    {
        $config = $app->make('config');
        $plane = $config->get('app.env');
        if (!is_string($plane) || EnvironmentPlane::tryFrom($plane) === null
            || $app->environment() !== $plane || $config->get('secrets.plane') !== $plane) {
            throw new InvalidSecretReferenceException('Environment plane configuration is inconsistent.');
        }

        if ($app->configurationIsCached()) {
            // Laravel skips dotenv and config files when a cache is present.
            $runtime = require $app->configPath('environment.php');
            if (array_key_exists('plane', $runtime) && $runtime['plane'] !== $plane) {
                throw new InvalidSecretReferenceException('Environment plane configuration is inconsistent.');
            }
        }
    }
}
