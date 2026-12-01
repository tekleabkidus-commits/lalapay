<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Application\Contracts;

use App\Kernel\Secrets\SecretValue;
use InvalidArgumentException;
use SensitiveParameter;

/** Private versioned equality proof for one immutable Flow 17 audit companion. */
final readonly class StaffTopupIntentSeal
{
    public const VERSION = 1;

    public function __construct(public string $keyVersion, public string $tag)
    {
        if (preg_match('/\A[A-Za-z0-9_.-]{1,64}\z/', $keyVersion) !== 1 || preg_match('/\A[0-9a-f]{64}\z/', $tag) !== 1) {
            throw new InvalidArgumentException('Malformed staff top-up intent seal.');
        }
    }

    public static function issue(
        #[SensitiveParameter] StaffTopupIntent $intent,
        int $ledgerId,
        string $correlation,
        string $keyVersion,
        SecretValue $key,
    ): self {
        $material = $key->reveal();
        if ($ledgerId < 1 || $correlation === '' || strlen($material) < 32) {
            throw new InvalidArgumentException('Incomplete private staff top-up seal context.');
        }

        $money = $intent->movement->signedAmount->jsonSerialize();
        $payload = json_encode([
            'lalapay/staff-top-up-intent/v1',
            $keyVersion,
            (string) $intent->account->tenantId->value,
            (string) $intent->account->accountId,
            (string) $intent->agentId,
            (string) $intent->actorId,
            $intent->reference->uuid,
            $intent->movement->type->value,
            $money['amount'],
            $money['currency'],
            $intent->movement->reason,
            $intent->bankReference,
            (string) $ledgerId,
            $correlation,
        ], JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_LINE_TERMINATORS);

        return new self($keyVersion, hash_hmac('sha256', $payload, $material));
    }

    /** The caller resolves the precise recorded key version through private custody. */
    public function verifies(
        #[SensitiveParameter] StaffTopupIntent $intent,
        int $ledgerId,
        string $correlation,
        string $resolvedKeyVersion,
        SecretValue $key,
    ): bool {
        if ($resolvedKeyVersion !== $this->keyVersion) {
            return false;
        }
        return hash_equals($this->tag, self::issue($intent, $ledgerId, $correlation, $resolvedKeyVersion, $key)->tag);
    }
}
