<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Infrastructure\Adapters;

use App\Kernel\Secrets\SecretAccessContext;
use App\Kernel\Secrets\SecretReference;
use App\Kernel\Secrets\SecretResolver;
use App\Kernel\Tenancy\TenantContext;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Application\Contracts\CallbackSigningFormat;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackTransportRejection as Rejected;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\VerifiedCallbackBody;
use DateInterval;
use DateTimeImmutable;
use InvalidArgumentException;

/** The caller must obtain the tenant/integration, format, key references and window from trusted configuration. */
final readonly class CallbackHmacVerifier
{
    public function __construct(
        private TenantContext $context,
        private TenantId $tenant,
        private int $integrationId,
        private CallbackSigningFormat $format,
        private SecretResolver $resolver,
        private SecretReference $currentKey,
        private int $windowSeconds = 300,
        private ?SecretReference $previousKey = null,
        private ?DateTimeImmutable $overlapStart = null,
        private ?DateTimeImmutable $overlapEnd = null,
    ) {
        if ($integrationId < 1 || $windowSeconds < 1
            || ($previousKey === null) !== ($overlapStart === null)
            || ($previousKey === null) !== ($overlapEnd === null)
            || ($previousKey !== null && ($overlapEnd <= $overlapStart || (string) $previousKey === (string) $currentKey
                || $previousKey->plane !== $currentKey->plane || $previousKey->namespace !== $currentKey->namespace))) {
            throw new InvalidArgumentException('Invalid callback verification configuration.');
        }
    }

    public function verify(TenantId $tenant, int $integrationId, SecretAccessContext $access, DateTimeImmutable $receivedAt,
        #[\SensitiveParameter] string $rawBody, string $timestampHeader, #[\SensitiveParameter] string $signatureHeader,
    ): VerifiedCallbackBody|Rejected {
        if ($tenant !== $this->tenant || $integrationId !== $this->integrationId) {
            throw new InvalidArgumentException('Callback verification requires the configured tenant and integration.');
        }
        $this->context->assertBinding($tenant);
        $mac = $this->format->decodeMac($signatureHeader);
        if ($mac === null || strlen($mac) !== 32) {
            return Rejected::InvalidSignature;
        }
        $bytes = $this->format->signedBytes($rawBody, $timestampHeader);
        $valid = $this->matches($this->currentKey, $access, $bytes, $mac);
        if ($this->previousKey !== null && $receivedAt >= $this->overlapStart && $receivedAt < $this->overlapEnd) {
            // Evaluate both active references throughout the overlap, including a current-key hit.
            $previousMatches = $this->matches($this->previousKey, $access, $bytes, $mac);
            $valid = $valid || $previousMatches;
        }
        if (!$valid) {
            return Rejected::InvalidSignature;
        }
        $signedAt = $this->format->signedAt($timestampHeader);
        $window = new DateInterval('PT'.$this->windowSeconds.'S');
        if ($signedAt === null || $signedAt < $receivedAt->sub($window) || $signedAt > $receivedAt->add($window)) {
            return Rejected::InvalidTimestamp;
        }
        $this->context->assertBinding($tenant);
        return new VerifiedCallbackBody($tenant, $integrationId, hash('sha256', $rawBody), $signedAt);
    }

    private function matches(SecretReference $reference, SecretAccessContext $access,
        #[\SensitiveParameter] string $bytes, #[\SensitiveParameter] string $mac): bool
    {
        $this->context->assertBinding($this->tenant);
        $key = $this->resolver->resolve($reference, $access);
        $this->context->assertBinding($this->tenant);
        return hash_equals(hash_hmac('sha256', $bytes, $key->reveal(), true), $mac);
    }
}
