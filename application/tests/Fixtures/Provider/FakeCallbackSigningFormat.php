<?php

declare(strict_types=1);

namespace Tests\Fixtures\Provider;

use App\Kernel\Clock\StoredInstant;
use App\Modules\ProviderIntegrations\Application\Contracts\CallbackSigningFormat;
use DateTimeImmutable;

/** Synthetic only. Real providers must supply their own authenticated signing bytes and header representations. */
final class FakeCallbackSigningFormat implements CallbackSigningFormat
{
    public function signedBytes(#[\SensitiveParameter] string $rawBody, string $timestampHeader): string
    {
        return $timestampHeader."\n".$rawBody;
    }

    public function decodeMac(#[\SensitiveParameter] string $signatureHeader): ?string
    {
        return preg_match('/\A[0-9a-f]{64}\z/', $signatureHeader) === 1 ? hex2bin($signatureHeader) : null;
    }

    public function signedAt(string $timestampHeader): ?DateTimeImmutable
    {
        return StoredInstant::tryParse($timestampHeader);
    }
}
