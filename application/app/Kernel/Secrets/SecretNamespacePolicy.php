<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** Exact names only: neither wildcards nor prefix-based namespace authorization. */
final readonly class SecretNamespacePolicy
{
    /** @var array<string, true> */
    private array $namespaces;

    /** @param array<array-key, mixed> $namespaces Raw config input, validated here into an exact namespace list. */
    public function __construct(public EnvironmentPlane $plane, #[\SensitiveParameter] array $namespaces)
    {
        if ($namespaces === [] || !array_is_list($namespaces)) {
            throw new \InvalidArgumentException('Secret namespace policy is invalid.');
        }
        $validated = [];
        foreach ($namespaces as $namespace) {
            if (!is_string($namespace) || preg_match('/\\A[a-z][a-z0-9-]{0,62}\\z/D', $namespace) !== 1
                || isset($validated[$namespace])) {
                throw new \InvalidArgumentException('Secret namespace policy is invalid.');
            }
            $validated[$namespace] = true;
        }
        $this->namespaces = $validated;
    }

    public function assertAllows(SecretReference $reference): void
    {
        if ($reference->plane !== $this->plane || !isset($this->namespaces[$reference->namespace])) {
            throw new SecretAccessDeniedException('Secret access is denied.');
        }
    }
}
