<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Tenancy\TenantId;
use InvalidArgumentException;

/** Portable original input for prospective provisioning. Custody of the accepted receipt belongs to the provisioning owner. */
final class ProspectiveTenantSeedRecord
{
    /**
     * @param array<string,mixed> $choices
     * @param list<string> $catalogCodes
     * @param array<string,string> $additionalSettingTypes
     */
    public static function capture(
        TenantId $tenant, string $reference, array $choices, string $catalogVersion, array $catalogCodes,
        array $additionalSettingTypes = [],
    ): string {
        $intent = ProspectiveTenantSeedManifest::accept($tenant, $reference, $choices, $catalogVersion, $catalogCodes, $additionalSettingTypes);
        return self::bytes($tenant, $reference, $choices, $intent, $additionalSettingTypes);
    }

    /**
     * @param array<string,mixed> $choices
     * @param array<string,string> $additionalSettingTypes
     */
    private static function bytes(
        TenantId $tenant, string $reference, array $choices, TenantSeedIntent $intent, array $additionalSettingTypes,
    ): string {
        // Save the values actually accepted, including every applied default.
        $choices['settings'] = $intent->settings;
        $definition = ProspectiveTenantSeedManifest::definition();
        return self::encode([
            'manifest_version' => $definition['version'],
            'definition_sha256' => hash('sha256', self::encode($definition)),
            'tenant_id' => $tenant->value,
            'provisioning_reference' => $reference,
            'additional_setting_types' => $additionalSettingTypes,
            'choices' => $choices,
        ]);
    }

    /**
     * Use the expected digest/reference from the independently retained original request and owner-supplied catalogs.
     * Revalidate on the caller's current binding. An unavailable or changed input cannot recover a historic choice.
     * @param list<string> $catalogCodes
     * @param array<string,string> $additionalSettingTypes
     */
    public static function restore(
        TenantId $tenant, string $reference, string $bytes, string $expectedSha256,
        string $catalogVersion, array $catalogCodes, array $additionalSettingTypes = [],
    ): TenantSeedIntent {
        if (preg_match('/\A[0-9a-f]{64}\z/', $expectedSha256) !== 1 || !hash_equals($expectedSha256, hash('sha256', $bytes))) {
            throw new InvalidArgumentException('Original prospective provisioning receipt does not match.');
        }
        $saved = json_decode($bytes, true, flags: JSON_THROW_ON_ERROR);
        if (!is_array($saved) || !is_array($saved['choices'] ?? null)) {
            throw new InvalidArgumentException('Invalid prospective provisioning record.');
        }
        $choices = $saved['choices'];
        $intent = ProspectiveTenantSeedManifest::accept($tenant, $reference, $choices, $catalogVersion, $catalogCodes, $additionalSettingTypes);
        $current = self::bytes($tenant, $reference, $choices, $intent, $additionalSettingTypes);
        if (!hash_equals($bytes, $current)) {
            throw new InvalidArgumentException('Original binding, definition or complete selections differ.');
        }
        return $intent;
    }

    /** @param array<array-key,mixed> $values */
    private static function encode(array $values): string
    {
        return json_encode(self::ordered($values), JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
    }

    /**
     * @param array<array-key,mixed> $values
     * @return array<array-key,mixed>
     */
    private static function ordered(array $values): array
    {
        if (!array_is_list($values)) {
            ksort($values, SORT_STRING);
        }
        foreach ($values as $key => $value) {
            if (is_array($value)) {
                $values[$key] = self::ordered($value);
            }
        }
        return $values;
    }
}
