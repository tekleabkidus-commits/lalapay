<?php

declare(strict_types=1);

namespace App\Kernel\Correlation;

use Illuminate\Http\Request;
use Illuminate\Support\Str;

/** Tracking only: an accepted client identifier is never an identity or grant. */
final readonly class CorrelationId
{
    private function __construct(public string $value) {}

    public static function mint(): self
    {
        return new self((string) Str::uuid());
    }

    public static function accepts(string $value): bool
    {
        return preg_match('/\A[a-zA-Z0-9_-]{16,64}\z/D', $value) === 1;
    }

    public static function forRequest(Request $request): self
    {
        $existing = $request->attributes->get(self::class);
        if ($existing instanceof self) {
            return $existing;
        }
        $values = $request->headers->all('X-Correlation-Id');
        $incoming = count($values) === 1 ? $values[0] : null;
        $id = is_string($incoming) && self::accepts($incoming)
            ? new self($incoming) : self::mint();
        $request->attributes->set(self::class, $id);
        // Retain the string attribute for existing internal callers.
        $request->attributes->set('correlation_id', $id->value);
        return $id;
    }
}
