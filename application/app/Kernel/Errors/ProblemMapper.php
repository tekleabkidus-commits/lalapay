<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use App\Kernel\Correlation\CorrelationId;
use DateTimeImmutable;
use DateTimeZone;
use Illuminate\Auth\Access\AuthorizationException;
use Illuminate\Auth\AuthenticationException;
use Illuminate\Database\RecordNotFoundException;
use Illuminate\Database\RecordsNotFoundException;
use Illuminate\Http\Request;
use Illuminate\Routing\Exceptions\BackedEnumCaseNotFoundException;
use Illuminate\Validation\ValidationException;
use Symfony\Component\HttpKernel\Exception\HttpExceptionInterface;
use Throwable;

final class ProblemMapper
{
    public function code(Throwable $error): ErrorCode
    {
        if ($error instanceof ApplicationException) {
            return $error->errorCode;
        }
        if ($error instanceof ValidationException) {
            return ErrorCode::ValidationFailed;
        }
        if ($error instanceof AuthenticationException) {
            return ErrorCode::Unauthenticated;
        }
        if ($error instanceof AuthorizationException) {
            return $error->status() === 404 ? ErrorCode::ResourceNotFound : ErrorCode::Forbidden;
        }
        // The safe handler renders directly, so normalize Laravel's missing-resource
        // exceptions here. RecordsNotFoundException also covers Eloquent model misses.
        if ($error instanceof BackedEnumCaseNotFoundException || $error instanceof RecordNotFoundException
            || $error instanceof RecordsNotFoundException) {
            return ErrorCode::ResourceNotFound;
        }
        if ($error instanceof HttpExceptionInterface) {
            return match ($error->getStatusCode()) {
                401 => ErrorCode::Unauthenticated, 403 => ErrorCode::Forbidden, 404 => ErrorCode::ResourceNotFound,
                422 => ErrorCode::ValidationFailed, 503 => ErrorCode::ServiceUnavailable,
                429 => $this->retryAfter($error) !== null ? ErrorCode::RateLimited : ErrorCode::InternalError,
                default => ErrorCode::InternalError,
            };
        }
        return ErrorCode::InternalError;
    }

    public function render(Request $request, Throwable $error): ProblemResponse
    {
        $code = $this->code($error);
        $id = CorrelationId::forRequest($request);
        $body = ['code' => $code->value, 'message' => $code->message(), 'detail' => null,
            'correlation_id' => $id->value, 'retryable' => $code->retryable()];
        if ($code === ErrorCode::ValidationFailed) {
            // Only the existing harmless HealthRequest field is owned. Unknown keys and
            // all validator text are withheld: either can contain submitted values.
            $errors = $error instanceof ValidationException ? $error->errors() : [];
            $fields = array_key_exists('probe', $errors) ? ['probe' => ['Input is invalid.']] : [];
            if ($fields === [] || count($errors) > count($fields)) {
                $fields['_request'] = ['One or more fields are invalid.'];
            }
            $body['fields'] = $fields;
        }
        if ($error instanceof StateConflictException && $error->resourceVersion !== null) {
            $body['resource_version'] = $error->resourceVersion;
        }
        $headers = ['Content-Type' => 'application/problem+json', 'X-Correlation-Id' => $id->value];
        if ($error instanceof HttpExceptionInterface && in_array($code, [ErrorCode::RateLimited, ErrorCode::ServiceUnavailable], true)) {
            $retryAfter = $this->retryAfter($error);
            if ($retryAfter !== null) { $headers['Retry-After'] = $retryAfter; }
        }
        return new ProblemResponse($body, $code->status(), $headers);
    }

    private function retryAfter(HttpExceptionInterface $error): ?string
    {
        // Project only this field from owner metadata. Multiple values are ambiguous.
        $headers = array_filter($error->getHeaders(), static fn ($name) => is_string($name)
            && strcasecmp($name, 'Retry-After') === 0, ARRAY_FILTER_USE_KEY);
        if (count($headers) !== 1) { return null; }
        $value = reset($headers);
        $unavailable = $error->getStatusCode() === 503;
        if ($unavailable && is_array($value) && array_keys($value) === [0]) { $value = $value[0]; }
        if (!is_string($value) && !is_int($value)) { return null; }
        $text = (string) $value;
        if (!$unavailable) {
            // Foundation's existing closed throttle profile.
            return preg_match('/\A[1-9][0-9]{0,7}\z/D', $text) === 1 ? $text : null;
        }
        if (ctype_digit($text)) { return ltrim($text, '0') ?: '0'; }

        // Only canonical, calendar-valid HTTP dates can cross the response boundary.
        if (preg_match('/\A[\x20-\x7E]{29}\z/D', $text) !== 1) { return null; }
        $date = DateTimeImmutable::createFromFormat('!'.DATE_RFC7231, $text, new DateTimeZone('UTC'));
        return $date !== false && $date->format(DATE_RFC7231) === $text ? $text : null;
    }
}
