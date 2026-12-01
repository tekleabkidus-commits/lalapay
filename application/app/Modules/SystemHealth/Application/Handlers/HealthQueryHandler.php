<?php

declare(strict_types=1);

namespace App\Modules\SystemHealth\Application\Handlers;

use App\Kernel\Clock\Clock;
use App\Kernel\Diagnostics\DiagnosticContext;
use Psr\Log\LoggerInterface;
use App\Modules\SystemHealth\Application\DTOs\HealthSummary;
use App\Modules\SystemHealth\Application\Queries\HealthQuery;

final readonly class HealthQueryHandler
{
    public function __construct(private Clock $clock, private LoggerInterface $logger) {}

    public function handle(HealthQuery $query): HealthSummary
    {
        $observation = $this->clock->now()->setTimezone(new \DateTimeZone('UTC'));
        $summary = new HealthSummary('booted', $observation->format(DATE_ATOM), $query->correlationId);
        $this->logger->info('health.query.completed', ['diagnostic' => DiagnosticContext::health($query->correlationId)]);
        return $summary;
    }
}
