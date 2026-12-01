<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Application\Contracts\JournalIntent;
use InvalidArgumentException;
use SensitiveParameter;

/** Comparison of persisted journal identity. Construct only from the bound operation and its pinned payload. */
final readonly class FinancialProviderIntent implements JournalIntent
{
    public function __construct(
        public TenantId $tenant,
        public int $integrationId,
        public FinancialAdapterMethod $method,
        private string $transactionReference,
        #[SensitiveParameter] private string $idempotencyKey,
        private string $payloadHash,
    ) {
        if ($integrationId < 1 || trim($transactionReference) === '' || trim($idempotencyKey) === '' || trim($payloadHash) === '') {
            throw new InvalidArgumentException('Incomplete provider journal identity.');
        }
    }

    public function tenantBinding(): TenantId
    {
        return $this->tenant;
    }

    public function integration(): int
    {
        return $this->integrationId;
    }

    public function isPlayerCredit(): bool
    {
        return $this->method === FinancialAdapterMethod::Credit;
    }

    public function isWithdrawalConfirmation(): bool
    {
        return $this->method === FinancialAdapterMethod::Confirm;
    }

    public function sharesIdempotencyKey(JournalIntent $other): bool
    {
        return $other instanceof self && $this->sameKeyAs($other);
    }

    public function hasTransactionReference(string $reference): bool
    {
        return $this->transactionReference === $reference;
    }

    public function sameKeyAs(self $other): bool
    {
        return $this->tenant->value === $other->tenant->value
            && $this->integrationId === $other->integrationId
            && $this->method === $other->method
            && hash_equals($this->idempotencyKey, $other->idempotencyKey);
    }

    public function sameIntentAs(self $other): bool
    {
        return $this->sameKeyAs($other) && $this->transactionReference === $other->transactionReference
            && hash_equals($this->payloadHash, $other->payloadHash);
    }

    public function matchesStoredContent(string $reference, #[SensitiveParameter] string $key, string $payloadHash): bool
    {
        return $this->transactionReference === $reference && hash_equals($this->idempotencyKey, $key)
            && hash_equals($this->payloadHash, $payloadHash);
    }
}
