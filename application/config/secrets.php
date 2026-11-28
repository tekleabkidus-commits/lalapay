<?php

declare(strict_types=1);

use App\Kernel\Secrets\EnvironmentPlane;
use App\Kernel\Secrets\InvalidSecretReferenceException;
use App\Kernel\Secrets\SecretNamespacePolicy;
use App\Kernel\Secrets\SecretReference;

$planeValue = env('APP_ENV', 'local');
$plane = is_string($planeValue) ? EnvironmentPlane::tryFrom($planeValue) : null;
if ($plane === null) {
    throw new InvalidSecretReferenceException('Secret environment configuration is invalid.');
}
$namespaces = ['framework'];
$validate = static function (#[\SensitiveParameter] mixed $value) use ($plane, $namespaces): ?string {
    // Unconfigured encryption is explicitly disabled until its audited runtime binding.
    if ($value === null || $value === '') {
        return null;
    }
    if (!is_string($value)) {
        throw new InvalidSecretReferenceException('Secret reference is invalid.');
    }
    $parsed = SecretReference::fromString($value);
    (new SecretNamespacePolicy($plane, $namespaces))->assertAllows($parsed);
    return (string) $parsed;
};
$reference = $validate(env('APP_KEY_REFERENCE'));
$previousInput = env('APP_PREVIOUS_KEY_REFERENCES', '');
if (!is_string($previousInput)) {
    throw new InvalidSecretReferenceException('Secret previous-key reference configuration is invalid.');
}
$previousReferences = [];
if ($previousInput !== '') {
    foreach (explode(',', $previousInput) as $value) {
        $previous = $validate(trim($value));
        if ($previous === null) {
            throw new InvalidSecretReferenceException('Secret previous-key reference configuration is invalid.');
        }
        $previousReferences[] = $previous;
    }
}

return [
    'plane' => $plane->value,
    'app_key_reference' => $reference,
    'previous_key_references' => array_values(array_unique($previousReferences)),
    'allowed_namespaces' => $namespaces,
    // No material or store adapter in config. E0.03 use-time binding is pending.
];
