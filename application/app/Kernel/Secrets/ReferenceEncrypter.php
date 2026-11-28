<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

use Closure;
use Illuminate\Contracts\Encryption\Encrypter as EncrypterContract;
use Illuminate\Contracts\Encryption\StringEncrypter;
use Illuminate\Encryption\Encrypter;

/** Delegates cryptography to Laravel; the long-lived binding retains references only. */
final readonly class ReferenceEncrypter implements EncrypterContract, StringEncrypter
{
    private ?SecretReference $current;
    /** @var list<SecretReference> */
    private array $previous;

    /** @param Closure(): SecretAccessContext $context */
    public function __construct(
        private SecretResolver $resolver,
        #[\SensitiveParameter] mixed $currentReference,
        #[\SensitiveParameter] mixed $previousReferences,
        private Closure $context,
        private string $cipherName = 'AES-256-CBC',
    ) {
        if (!in_array($cipherName, ['AES-256-CBC', 'AES-256-GCM'], true)) {
            throw new SecretUnavailableException('Application cipher configuration is unsupported.');
        }
        $this->current = $currentReference === null ? null : $this->parse($currentReference);
        if (!is_array($previousReferences) || !array_is_list($previousReferences)) {
            throw new InvalidSecretReferenceException('Previous key reference configuration is invalid.');
        }
        $previous = [];
        foreach ($previousReferences as $reference) { $previous[] = $this->parse($reference); }
        $this->previous = $previous;
    }

    public function encrypt(#[\SensitiveParameter] mixed $value, mixed $serialize = true): string
    {
        return $this->cipher()->encrypt($value, $serialize);
    }

    public function decrypt(mixed $payload, mixed $unserialize = true): mixed
    {
        return $this->cipher()->decrypt($payload, $unserialize);
    }

    public function encryptString(#[\SensitiveParameter] mixed $value): string
    {
        return $this->cipher()->encryptString($value);
    }

    public function decryptString(mixed $payload): string
    {
        return $this->cipher()->decryptString($payload);
    }

    public function getKey(): string { return $this->keys()[0]; }
    /** @return list<string> */
    public function getAllKeys(): array { return $this->keys(); }
    /** @return list<string> */
    public function getPreviousKeys(): array { return array_slice($this->keys(), 1); }

    private function cipher(): Encrypter
    {
        $keys = $this->keys();
        return (new Encrypter($keys[0], $this->cipherName))->previousKeys(array_slice($keys, 1));
    }

    /** @return non-empty-list<string> */
    private function keys(): array
    {
        if ($this->current === null) {
            throw new SecretUnavailableException('Application encryption is not configured.');
        }
        $context = ($this->context)();
        $keys = [$this->decode($this->resolver->resolve($this->current, $context)->reveal())];
        foreach ($this->previous as $reference) {
            $keys[] = $this->decode($this->resolver->resolve($reference, $context)->reveal());
        }
        return $keys;
    }

    private function decode(#[\SensitiveParameter] string $material): string
    {
        $key = str_starts_with($material, 'base64:') ? base64_decode(substr($material, 7), true) : $material;
        if (!is_string($key) || strlen($key) !== 32) {
            throw new SecretUnavailableException('Application encryption key is unavailable or invalid.');
        }
        return $key;
    }

    private function parse(#[\SensitiveParameter] mixed $value): SecretReference
    {
        if (!is_string($value)) {
            throw new InvalidSecretReferenceException('Secret reference is invalid.');
        }
        return SecretReference::fromString($value);
    }

    /** @return array<string, string> */
    public function __debugInfo(): array { return ['encryption' => 'audited use-time references; values redacted']; }
    /** @return never */
    public function __serialize(): array { throw new \LogicException('Encryption services cannot be serialized.'); }
}
