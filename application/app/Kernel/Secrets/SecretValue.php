<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/**
 * An opaque process-memory value. Explicit reveal is for the consuming crypto/connector call.
 * It must never be assigned into config, a DTO, logs, job payloads, or database records.
 */
final readonly class SecretValue implements \Stringable, \JsonSerializable
{
    private \SensitiveParameterValue $protected;

    public function __construct(#[\SensitiveParameter] string $value)
    {
        if ($value === '') {
            throw new SecretUnavailableException('Secret is unavailable.');
        }
        // The native wrapper also hides material from var_export of this object's properties.
        $this->protected = new \SensitiveParameterValue($value);
    }

    public function reveal(): string
    {
        $value = $this->protected->getValue();
        if (!is_string($value)) {
            throw new SecretUnavailableException('Secret is unavailable.');
        }
        return $value;
    }

    public function __toString(): string
    {
        return '[REDACTED]';
    }

    public function jsonSerialize(): string
    {
        return '[REDACTED]';
    }

    /** @return array<string, string> */
    public function __debugInfo(): array
    {
        return ['value' => '[REDACTED]'];
    }

    /** @return never */
    public function __serialize(): array
    {
        throw new \LogicException('Secret values cannot be serialized.');
    }
}

