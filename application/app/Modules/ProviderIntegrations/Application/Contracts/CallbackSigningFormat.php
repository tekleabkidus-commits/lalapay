<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Application\Contracts;

use DateTimeImmutable;

/** Pinned HMAC adapter format. It must authenticate the exact timestamp header and unmodified body. */
interface CallbackSigningFormat
{
    public function signedBytes(#[\SensitiveParameter] string $rawBody, string $timestampHeader): string;

    /** Decode the adapter's signature header to a binary SHA-256 MAC. */
    public function decodeMac(#[\SensitiveParameter] string $signatureHeader): ?string;

    public function signedAt(string $timestampHeader): ?DateTimeImmutable;
}
