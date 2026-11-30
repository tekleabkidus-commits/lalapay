<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

/** Internal diagnostic names, not a public domain-event registry. */
enum DiagnosticEvent: string
{
    case HealthCompleted = 'health.query.completed';
    case HealthResponse = 'health.http.response';
    case ApplicationError = 'application.error';
    case FoundationProofRecorded = 'foundation.proof.recorded';

    public function module(): string
    {
        return match ($this) {
            self::HealthCompleted, self::HealthResponse => 'SystemHealth',
            self::ApplicationError => 'Kernel',
            self::FoundationProofRecorded => 'FoundationProof',
        };
    }
}
