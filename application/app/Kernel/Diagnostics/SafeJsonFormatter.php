<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use App\Kernel\Correlation\CorrelationId;
use Illuminate\Contracts\Container\Container;
use Illuminate\Http\Request;
use Monolog\Formatter\FormatterInterface;
use Monolog\LogRecord;

/** Drop unknown context wholesale, including keys, nested objects, extra and message. */
final readonly class SafeJsonFormatter implements FormatterInterface
{
    public function __construct(private Container $container) {}

    public function format(LogRecord $record): string
    {
        $diagnostic = $record->context['diagnostic'] ?? null;
        $diagnostic = $diagnostic instanceof DiagnosticContext ? $diagnostic : null;
        $id = $diagnostic?->correlationId;
        if ($id === null && $this->container->bound('request')) {
            $request = $this->container->make('request');
            $id = $request instanceof Request ? CorrelationId::forRequest($request) : null;
        }
        $code = $diagnostic?->errorCode;
        return json_encode([
            'timestamp' => $record->datetime->setTimezone(new \DateTimeZone('UTC'))->format(DATE_ATOM),
            'level' => strtolower($record->level->getName()), 'tenant_id' => $diagnostic?->tenantId?->value,
            'module' => $diagnostic?->event->module() ?? 'Kernel',
            'correlation_id' => $id?->value,
            'event' => $diagnostic?->event->value ?? 'diagnostic.redacted',
            'context' => ['code' => $code?->value, 'base' => $code?->category(), 'cause' => $diagnostic?->cause->value,
                'unstructured_content' => 'REDACTED', 'tenant_context' => $diagnostic?->tenantId === null ? 'UNAVAILABLE' : 'BOUND'],
        ], JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES) . "\n";
    }

    /** @param array<LogRecord> $records */
    public function formatBatch(array $records): string
    {
        return implode('', array_map($this->format(...), $records));
    }
}
