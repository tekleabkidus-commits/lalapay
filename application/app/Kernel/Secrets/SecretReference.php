<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** A proposed canonical reference syntax; this object never contains secret material. */
final readonly class SecretReference implements \Stringable
{
    private function __construct(
        public EnvironmentPlane $plane,
        public string $namespace,
        public string $path,
    ) {
    }

    public static function fromString(#[\SensitiveParameter] string $reference): self
    {
        // No URL decoding or normalization: equivalent encodings must not cross a namespace check.
        if (strlen($reference) > 350 || preg_match(
            '~\\Asecret://(local|ci|staging|production)/([a-z][a-z0-9-]{0,62})/([a-z0-9][a-z0-9_-]{0,63}(?:/[a-z0-9][a-z0-9_-]{0,63}){0,3})\\z~D',
            $reference,
            $matches,
        ) !== 1) {
            throw new InvalidSecretReferenceException('Secret reference is invalid.');
        }

        return new self(EnvironmentPlane::from($matches[1]), $matches[2], $matches[3]);
    }

    public function __toString(): string
    {
        return 'secret://' . $this->plane->value . '/' . $this->namespace . '/' . $this->path;
    }
}

