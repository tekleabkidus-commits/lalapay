<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Accepted owner inputs for this binding, supplied from the original provisioning record. */
final readonly class TenantSeedIntent
{
    /**
     * @param list<string>|null $methodCodes Required adopted catalog codes. null means the selection is unknown.
     * @param array<string, string|int|bool|null>|null $settings Full accepted initial configuration fields, excluding metadata.
     * @param array<string, string|null>|null $branding Full accepted structured branding fields, excluding metadata.
     */
    public function __construct(
        private TenantId $binding,
        private string $provisioningReference,
        private string $seedVersion,
        public ?string $methodUnavailableReasonCode = null,
        public ?string $networkOutageReasonCode = null,
        public ?array $methodCodes = null,
        public ?array $settings = null,
        public ?array $branding = null,
    ) {
        if (trim($provisioningReference) === '' || trim($seedVersion) === '') {
            throw new InvalidArgumentException('Missing provisioning intent identity.');
        }
        $codes = array_filter([$methodUnavailableReasonCode, $networkOutageReasonCode], static fn (?string $code): bool => $code !== null);
        $codes[] = 'AGENT_UNABLE_TO_PROCESS';
        if (count($codes) !== count(array_unique($codes, SORT_STRING)) || in_array('', array_map(trim(...), $codes), true)) {
            throw new InvalidArgumentException('Invalid editable reason identifiers.');
        }
        foreach ($methodCodes ?? [] as $code) {
            if (trim($code) === '') {
                throw new InvalidArgumentException('Invalid selected catalog code.');
            }
        }
    }

    public function belongsTo(TenantId $binding): bool
    {
        return $this->binding === $binding;
    }

    public function sameRequest(self $other): bool
    {
        $methods = $this->methodCodes;
        $otherMethods = $other->methodCodes;
        if ($methods !== null && $otherMethods !== null) {
            sort($methods, SORT_STRING);
            sort($otherMethods, SORT_STRING);
        }

        return $this->binding === $other->binding
            && $this->provisioningReference === $other->provisioningReference && $this->seedVersion === $other->seedVersion
            && $this->methodUnavailableReasonCode === $other->methodUnavailableReasonCode
            && $this->networkOutageReasonCode === $other->networkOutageReasonCode
            && $methods === $otherMethods && self::sameFields($this->settings, $other->settings)
            && self::sameFields($this->branding, $other->branding);
    }

    /**
     * @param array<string, string|int|bool|null>|null $left
     * @param array<string, string|int|bool|null>|null $right
     */
    private static function sameFields(?array $left, ?array $right): bool
    {
        if ($left === null || $right === null) {
            return $left === $right;
        }
        ksort($left);
        ksort($right);
        return $left === $right;
    }
}
