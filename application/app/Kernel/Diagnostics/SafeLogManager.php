<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use Illuminate\Log\LogManager;
use Illuminate\Contracts\Events\Dispatcher;
use Illuminate\Log\Logger;
use Monolog\Formatter\FormatterInterface;
use Psr\Log\LoggerInterface;
use Throwable;

/** Own both Laravel event delivery and final formatting, including emergency fallback. */
final class SafeLogManager extends LogManager
{
    /**
     * @param array<array-key, mixed> $channels
     * @param string|null $channel
     */
    public function stack(array $channels, $channel = null): LoggerInterface
    {
        return new SafeLogger($this->createStackDriver(['channels' => $channels, 'name' => $channel]),
            $this->app->make(Dispatcher::class), $this->app);
    }

    /**
     * @param string $name
     * @param array<string, mixed>|null $config
     */
    protected function get($name, ?array $config = null): LoggerInterface
    {
        if (isset($this->channels[$name])) {
            return $this->channels[$name];
        }
        try {
            $logger = new SafeLogger($this->resolve($name, $config), $this->app->make(Dispatcher::class), $this->app);
            // Do not install ContextLogProcessor or copy ambient shared context.
            // Diagnostics use the explicit owned DTO; arbitrary baggage is not admitted.
            return $this->channels[$name] = $this->tap($name, $logger);
        } catch (Throwable) {
            $logger = $this->createEmergencyLogger();
            $logger->emergency('diagnostic.redacted');
            return $logger;
        }
    }

    protected function createEmergencyLogger(): LoggerInterface
    {
        $logger = parent::createEmergencyLogger();
        if (!$logger instanceof Logger) {
            throw new \LogicException('Emergency logging contract is unavailable.');
        }
        return new SafeLogger($logger->getLogger(), $this->app->make(Dispatcher::class), $this->app);
    }

    protected function formatter(): FormatterInterface
    {
        return new SafeJsonFormatter($this->app);
    }
}
