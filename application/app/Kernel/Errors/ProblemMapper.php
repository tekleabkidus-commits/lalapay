<?php

declare(strict_types=1);

namespace App\Kernel\Errors;

use App\Kernel\Correlation\CorrelationId;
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
        if ($code === ErrorCode::RateLimited && $error instanceof HttpExceptionInterface) {
            $headers['Retry-After'] = $this->retryAfter($error);
        }
        return new ProblemResponse($body, $code->status(), $headers);
    }

    private function retryAfter(HttpExceptionInterface $error): ?string
    {
        // Closed delta-seconds format. Never forward arbitrary exception headers/cookies.
        foreach ($error->getHeaders() as $key => $value) {
            if (strtolower($key) === 'retry-after' && (is_string($value) || is_int($value))
                && preg_match('/\A(?:0|[1-9][0-9]{0,7})\z/D', (string) $value) === 1) {
                return (string) $value;
            }
        }
        return null;
    }
}
