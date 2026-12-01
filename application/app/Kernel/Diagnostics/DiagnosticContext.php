<?php

declare(strict_types=1);

namespace App\Kernel\Diagnostics;

use App\Kernel\Correlation\CorrelationId;
use App\Kernel\Errors\ErrorCode;
use App\Kernel\Tenancy\TenantId;

/** Closed diagnostic projection. No raw payload, identifiers, Throwable or free text. */
final readonly class DiagnosticContext
{
    private function __construct(public CorrelationId $correlationId, public ?ErrorCode $errorCode,
        public DiagnosticCause $cause = DiagnosticCause::Unclassified,
        public ?TenantId $tenantId = null, public DiagnosticEvent $event = DiagnosticEvent::ApplicationError,
        public ?HttpStatusClass $httpStatusClass = null) {}

    public static function failure(CorrelationId $id, ErrorCode $code, DiagnosticCause $cause = DiagnosticCause::Unclassified, ?TenantId $tenantId = null): self
    {
        return new self($id, $code, $cause, $tenantId);
    }
    public static function health(CorrelationId $id): self
    {
        return new self($id, null, event: DiagnosticEvent::HealthCompleted);
    }

    public static function healthResponse(CorrelationId $id, int $status): self
    {
        return new self($id, null, event: DiagnosticEvent::HealthResponse, httpStatusClass: HttpStatusClass::fromStatus($status));
    }

    public static function foundationProof(CorrelationId $id, TenantId $tenantId): self
    {
        return new self($id, null, tenantId: $tenantId, event: DiagnosticEvent::FoundationProofRecorded);
    }
}
