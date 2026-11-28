<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

/** Foundation subset of api/09; adding a case does not implement its domain. */
enum ErrorCode: string
{
    case Unauthenticated = 'UNAUTHENTICATED';
    case Forbidden = 'FORBIDDEN';
    case TenantMismatch = 'TENANT_MISMATCH';
    case ResourceNotFound = 'RESOURCE_NOT_FOUND';
    case ValidationFailed = 'VALIDATION_FAILED';
    case StaleResourceVersion = 'STALE_RESOURCE_VERSION';
    case RateLimited = 'RATE_LIMITED';
    case ServiceUnavailable = 'SERVICE_UNAVAILABLE';
    case MissingTenantContext = 'MISSING_TENANT_CONTEXT';
    case InternalError = 'INTERNAL_ERROR';

    public function status(): int
    {
        return match ($this) {
            self::Unauthenticated => 401, self::Forbidden, self::TenantMismatch => 403, self::ResourceNotFound => 404,
            self::ValidationFailed => 422, self::StaleResourceVersion => 409, self::RateLimited => 429,
            self::ServiceUnavailable => 503, self::MissingTenantContext, self::InternalError => 500,
        };
    }

    public function message(): string
    {
        return match ($this) {
            self::Unauthenticated => 'Authentication is required.', self::Forbidden => 'Access is denied.',
            self::TenantMismatch => 'Tenant context does not match.',
            self::ResourceNotFound => 'Resource not found.', self::ValidationFailed => 'Input is invalid.',
            self::StaleResourceVersion => 'Refresh the resource before trying again.',
            self::RateLimited => 'Too many requests.', self::ServiceUnavailable => 'Service temporarily unavailable.',
            self::MissingTenantContext, self::InternalError => 'An internal error occurred.',
        };
    }

    public function retryable(): bool
    {
        // Login, corrected input and refreshed state require action, not blind replay.
        return $this === self::RateLimited || $this === self::ServiceUnavailable;
    }

    public function category(): string
    {
        return match ($this) {
            self::Unauthenticated, self::Forbidden, self::TenantMismatch => 'AuthorizationException',
            self::ResourceNotFound, self::ValidationFailed => 'ResourceException',
            self::StaleResourceVersion => 'StateConflictException',
            self::ServiceUnavailable => 'TransientInfraException',
            self::RateLimited => 'RateLimit',
            self::MissingTenantContext => 'IntegrityViolationException',
            self::InternalError => 'UnexpectedException',
        };
    }
}
