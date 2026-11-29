<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use App\Kernel\Correlation\RequestCorrelationScope;
use App\Kernel\Tenancy\TenantContext;
use Illuminate\Contracts\Container\Container;
use Illuminate\Contracts\Events\Dispatcher;
use Illuminate\Log\Logger;
use InvalidArgumentException;
use Psr\Log\LoggerInterface;

/** Project before both the underlying logger and Laravel's MessageLogged event. */
final class SafeLogger extends Logger
{
    public function __construct(LoggerInterface $logger, Dispatcher $dispatcher, private readonly Container $container)
    {
        parent::__construct($logger, $dispatcher);
    }

    /**
     * @param mixed $level
     * @param mixed $message
     * @param array<array-key, mixed> $context
     */
    protected function writeLog($level, $message, $context): void
    {
        if (!in_array($level, ['emergency', 'alert', 'critical', 'error', 'warning', 'notice', 'info', 'debug'], true)) {
            throw new InvalidArgumentException('Unknown log level.');
        }
        if (method_exists($this->logger, 'isHandling') && !$this->logger->isHandling($level)) {
            return;
        }
        // Only per-call typed diagnostics are admitted. Ambient/shared context can
        // contain raw data or an earlier execution's tracking ID and is not merged.
        $diagnostic = $context['diagnostic'] ?? null;
        $diagnostic = $diagnostic instanceof DiagnosticContext ? $diagnostic : null;
        $id = $diagnostic->correlationId ?? RequestCorrelationScope::current($this->container);
        $tenant = $diagnostic?->tenantId;
        // Bootstrap logging must not initialize a tenant execution service.
        if ($diagnostic === null && $this->container->resolved(TenantContext::class)) {
            $tenant = $this->container->make(TenantContext::class)->currentOrNull();
        }
        $attribution = new LogAttribution($id, $tenant);
        $safeMessage = $diagnostic?->event->value ?? 'diagnostic.redacted';
        $safeContext = ['correlation_id' => $attribution->correlationId, 'tenant_id' => $attribution->tenantId];
        if ($diagnostic !== null) {
            $safeContext['diagnostic'] = $diagnostic;
        }
        // Never call formatMessage on the original input: even object conversion
        // hooks would execute before a sink-only formatter could redact it.
        $this->logger->log($level, $safeMessage, $safeContext + [LogAttribution::class => $attribution]);
        $this->fireLogEvent($level, $safeMessage, $safeContext);
    }
}
