<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use Monolog\Formatter\FormatterInterface;
use Monolog\LogRecord;

/** Drop unknown context wholesale, including keys, nested objects, extra and message. */
final readonly class SafeJsonFormatter implements FormatterInterface
{
    public function format(LogRecord $record): string
    {
        $diagnostic = $record->context['diagnostic'] ?? null;
        $diagnostic = $diagnostic instanceof DiagnosticContext ? $diagnostic : null;
        $attribution = $record->context[LogAttribution::class] ?? null;
        $attribution = $attribution instanceof LogAttribution ? $attribution : null;
        $id = $diagnostic->correlationId->value ?? $attribution?->correlationId;
        $tenant = $diagnostic !== null ? $diagnostic->tenantId?->value : $attribution?->tenantId;
        $code = $diagnostic?->errorCode;
        $context = ['code' => $code?->value, 'base' => $code?->category(), 'cause' => $diagnostic?->cause->value,
            'unstructured_content' => 'REDACTED', 'tenant_context' => $tenant === null ? 'UNAVAILABLE' : 'BOUND'];
        if ($diagnostic?->httpStatusClass !== null) {
            $context['metric'] = [
                'name' => 'platform_system_health_responses_total',
                'type' => 'counter',
                'delta' => 1,
                'labels' => ['module' => $diagnostic->event->module(), 'outcome' => $diagnostic->httpStatusClass->value],
            ];
        }
        return json_encode([
            'timestamp' => $record->datetime->setTimezone(new \DateTimeZone('UTC'))->format(DATE_ATOM),
            'level' => strtolower($record->level->getName()), 'tenant_id' => $tenant,
            'module' => $diagnostic?->event->module() ?? 'Kernel',
            'correlation_id' => $id,
            'event' => $diagnostic?->event->value ?? 'diagnostic.redacted',
            'context' => $context,
        ], JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES) . "\n";
    }

    /** @param array<LogRecord> $records */
    public function formatBatch(array $records): string
    {
        return implode('', array_map($this->format(...), $records));
    }
}
