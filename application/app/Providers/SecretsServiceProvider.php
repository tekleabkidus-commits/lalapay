<?php

declare(strict_types=1);

namespace App\Providers;

use App\Kernel\Secrets\EnvironmentPlane;
use App\Kernel\Secrets\ReferenceEncrypter;
use App\Kernel\Secrets\SecretAccessAuditor;
use App\Kernel\Secrets\SecretAccessContext;
use App\Kernel\Secrets\SecretNamespacePolicy;
use App\Kernel\Secrets\SecretResolver;
use App\Kernel\Secrets\SecretStore;
use App\Kernel\Secrets\UnavailableSecretAccessAuditor;
use App\Kernel\Secrets\UnavailableSecretStore;
use Illuminate\Contracts\Foundation\Application;
use Illuminate\Contracts\Config\Repository;
use Illuminate\Http\Request;
use Illuminate\Support\ServiceProvider;
use Illuminate\Support\Str;

final class SecretsServiceProvider extends ServiceProvider
{
    public function register(): void
    {
        $this->app->bind(SecretStore::class, UnavailableSecretStore::class);
        $this->app->bind(SecretAccessAuditor::class, UnavailableSecretAccessAuditor::class);
        $this->app->bind(SecretNamespacePolicy::class, static function (Application $app): SecretNamespacePolicy {
            $config = $app->make(Repository::class);
            return new SecretNamespacePolicy(EnvironmentPlane::from((string) $config->get('secrets.plane')), (array) $config->get('secrets.allowed_namespaces'));
        });
        $this->app->bind('encrypter', static function (Application $app): ReferenceEncrypter {
            $config = $app->make(Repository::class);
            return new ReferenceEncrypter(
                $app->make(SecretResolver::class), $config->get('secrets.app_key_reference'),
                $config->get('secrets.previous_key_references', []),
                static function () use ($app): SecretAccessContext {
                    $request = $app->bound('request') ? $app->make('request') : null;
                    $id = $request instanceof Request ? $request->attributes->get('correlation_id') : null;
                    $correlation = is_string($id) && preg_match('/\A[A-Za-z0-9_-]{16,64}\z/D', $id) === 1 ? $id : (string) Str::uuid();
                    return new SecretAccessContext('framework.encryption', $correlation);
                },
                (string) $config->get('app.cipher'),
            );
        });
    }
}
