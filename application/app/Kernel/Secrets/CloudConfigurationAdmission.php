<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

use Illuminate\Foundation\Application;
use Illuminate\Foundation\Bootstrap\LoadConfiguration;
use RuntimeException;

/** Keep Cloud attachments outside the E0 configuration and credential boundary. */
final class CloudConfigurationAdmission
{
    private const DEFAULT_SOCKET = 'unix:///tmp/cloud-init.sock';
    private const LEVELS = ['emergency', 'alert', 'critical', 'error', 'warning', 'notice', 'info', 'debug'];
    private const FAILURE = 'Cloud resource configuration is unavailable for this release.';

    public static function register(Application $app): void
    {
        // The constructor installs Cloud wildcard listeners. This exact-name listener
        // runs first, after dotenv and owned logging config exist but before Cloud
        // reads attachment data or registers a connector or reporter.
        $nativeCloud = laravel_cloud();
        $app->afterBootstrapping(LoadConfiguration::class, static function (Application $app) use ($nativeCloud): void {
            if ($nativeCloud || laravel_cloud()) {
                self::checkEnvironment();
            }
            // A cache produced by an older release may outlive its Cloud environment.
            if ($app->configurationIsCached()) {
                self::checkCached($app);
            }
        });
    }

    private static function checkEnvironment(): void
    {
        foreach (['LARAVEL_CLOUD_DISK_CONFIG', 'LARAVEL_CLOUD_MANAGED_QUEUES_CONFIG',
            'LARAVEL_CLOUD_EXCEPTIONS', 'DB_READ_HOST'] as $key) {
            if (isset($_ENV[$key]) || isset($_SERVER[$key])) {
                throw new RuntimeException(self::FAILURE);
            }
        }
        $socket = $_ENV['LARAVEL_CLOUD_LOG_SOCKET'] ?? $_SERVER['LARAVEL_CLOUD_LOG_SOCKET'] ?? self::DEFAULT_SOCKET;
        $level = $_ENV['LOG_LEVEL'] ?? $_SERVER['LOG_LEVEL'] ?? 'debug';
        if ($socket !== self::DEFAULT_SOCKET || !in_array($level, self::LEVELS, true)) {
            throw new RuntimeException(self::FAILURE);
        }
    }

    private static function checkCached(Application $app): void
    {
        $config = $app->make('config');
        // Disk names are interpreted as dotted paths: even an unexpected nested
        // property under the trusted local disk can retain an attachment.
        $ownedFilesystems = require $app->configPath('filesystems.php');
        if ($config->get('filesystems') !== $ownedFilesystems
            || $config->get('queue.connections') !== [] || $config->get('queue.default') !== 'disabled'
            || $config->get('database.connections') !== [] || $config->get('database.redis') !== []
            || $config->has('_cloud.exceptions')) {
            throw new RuntimeException(self::FAILURE);
        }
        foreach (['logging.channels.cloud', 'logging.channels.laravel-cloud-socket'] as $channel) {
            if ($config->has($channel) && ($config->get($channel.'.with.connectionString') !== self::DEFAULT_SOCKET
                || !in_array($config->get($channel.'.level'), self::LEVELS, true))) {
                throw new RuntimeException(self::FAILURE);
            }
        }
    }
}
