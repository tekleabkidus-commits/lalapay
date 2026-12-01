<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Accepted owner inputs for this binding, supplied from the original provisioning record. */
final readonly class TenantSeedIntent
{
    /** Offline storage mapping for the optional structured fields in Spec §4.1. */
    public const BRANDING_FIELDS = [
        'brand_name', 'short_name', 'primary_logo', 'secondary_logo', 'light_mode_logo', 'dark_mode_logo', 'favicon',
        'pwa_app_icon', 'primary_color', 'secondary_color', 'accent_color', 'background_color', 'text_color',
        'login_background', 'login_title', 'login_subtitle', 'backoffice_display_name', 'agent_portal_display_name',
        'support_telegram_link', 'support_phone', 'support_email', 'languages', 'currency', 'timezone',
        'date_time_format', 'number_format', 'notification_branding',
    ];

    /**
     * @param list<string>|null $methodCodes Required adopted catalog codes. null means the selection is unknown.
     * @param array<string, string|int|bool|null>|null $settings Full accepted initial configuration fields, excluding metadata.
     * @param array<string, string|null>|null $branding Full accepted structured branding fields, excluding metadata.
     * @param array<string,array<string,string>>|null $reasonChoices Exact prospective editable reason attributes.
     * @param array<string,array<string,bool>>|null $methodChoices Per-method selections accepted for a new tenant.
     * @param array<string,string>|null $catalogVersions Versioned owner inputs to prospective provisioning.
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
        public ?array $reasonChoices = null,
        public ?array $methodChoices = null,
        public ?array $catalogVersions = null,
        public bool $prospective = false,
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

        return $this->prospective === $other->prospective && $this->binding === $other->binding
            && $this->provisioningReference === $other->provisioningReference && $this->seedVersion === $other->seedVersion
            && $this->methodUnavailableReasonCode === $other->methodUnavailableReasonCode
            && $this->networkOutageReasonCode === $other->networkOutageReasonCode
            && $methods === $otherMethods && self::sameFields($this->settings, $other->settings)
            && self::sameFields($this->branding, $other->branding)
            && self::sameNestedFields($this->reasonChoices, $other->reasonChoices)
            && self::sameNestedFields($this->methodChoices, $other->methodChoices)
            && self::sameFields($this->catalogVersions, $other->catalogVersions);
    }

    /**
     * @param array<string, array<string,string|bool>>|null $left
     * @param array<string, array<string,string|bool>>|null $right
     */
    private static function sameNestedFields(?array $left, ?array $right): bool
    {
        if ($left === null || $right === null) {
            return $left === $right;
        }
        if (count($left) !== count($right)) {
            return false;
        }
        foreach ($left as $name => $fields) {
            if (!self::sameFields($fields, $right[$name] ?? null)) {
                return false;
            }
        }
        return true;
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
