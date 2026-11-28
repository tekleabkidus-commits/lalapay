<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/**
 * Local/CI synthetic fixture adapter only. Never bind for staging or production.
 * Values must be created/injected in process memory; this adapter reads no environment,
 * configuration, filesystem, external secret store, database, network or provider.
 */
final class InMemoryLocalSecretStore implements SecretStore
{
    /** @var array<string, SecretValue> */
    private array $values = [];

    /** @param array<array-key, mixed> $values Raw fixture injection, validated as canonical reference to synthetic string. */
    public function __construct(
        private readonly EnvironmentPlane $plane,
        #[\SensitiveParameter] array $values,
    ) {
        if (!in_array($plane, [EnvironmentPlane::Local, EnvironmentPlane::Ci], true)) {
            throw new SecretAccessDeniedException('The synthetic secret adapter is restricted to local and CI.');
        }
        foreach ($values as $reference => $value) {
            if (!is_string($reference) || !is_string($value)) {
                throw new SecretUnavailableException('Synthetic secret input is invalid.');
            }
            $parsed = SecretReference::fromString($reference);
            if ($parsed->plane !== $plane) {
                throw new SecretAccessDeniedException('Synthetic secret environment does not match.');
            }
            $this->values[(string) $parsed] = new SecretValue($value);
        }
    }

    public function read(SecretReference $reference): SecretValue
    {
        if ($reference->plane !== $this->plane) {
            throw new SecretAccessDeniedException('Secret access is denied.');
        }

        return $this->values[(string) $reference] ?? throw new SecretUnavailableException('Secret is unavailable.');
    }

    /** @return array<string, string|int> */
    public function __debugInfo(): array
    {
        return ['plane' => $this->plane->value, 'entries' => count($this->values), 'values' => '[REDACTED]'];
    }

    /** @return never */
    public function __serialize(): array
    {
        throw new \LogicException('Synthetic secret stores cannot be serialized.');
    }
}
