<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Application\Contracts;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Tenancy\TenantId;
use DateTimeZone;
use InvalidArgumentException;

/** Assemble a future accepted choice record. Never reconstructs a missing prior provisioning intent. */
final class ProspectiveTenantSeedManifest
{
    /** @return array<string,mixed> */
    public static function definition(): array
    {
        $file = dirname(__DIR__, 5).'/resources/provisioning/tenant-v1.json';
        $contents = file_get_contents($file);
        if ($contents === false) {
            throw new \RuntimeException('Prospective provisioning definition unavailable.');
        }
        return json_decode($contents, true, flags: JSON_THROW_ON_ERROR);
    }

    /**
     * @param array<string,mixed> $choices Accepted new tenant choices with a source catalog revision.
     * @param list<string> $catalogCodes Actual method codes supplied by the named catalog owner.
     * @param array<array-key,string> $additionalSettingTypes Extra physical columns supplied by the schema owner as int/bool/string or their nullable variants.
     */
    public static function accept(
        TenantId $binding, string $reference, array $choices, string $catalogVersion, array $catalogCodes, array $additionalSettingTypes = [],
    ): TenantSeedIntent {
        $profile = self::definition();
        $groups = ['settings','methods','editable_reasons','branding','catalogs'];
        if (array_diff(array_keys($choices), $groups) !== []) {
            throw new InvalidArgumentException('Unknown prospective choice group.');
        }
        foreach ($groups as $group) {
            if (!isset($choices[$group]) || !is_array($choices[$group])) {
                throw new InvalidArgumentException('Incomplete prospective choices: '.$group);
            }
        }
        $catalogs = $choices['catalogs'];
        $requiredCatalogs = ['payment_methods','reports','fraud_pages'];
        if (array_diff(array_keys($catalogs), $requiredCatalogs) !== []) {
            throw new InvalidArgumentException('Unknown catalog choice.');
        }
        foreach ($requiredCatalogs as $catalog) {
            if (!is_string($catalogs[$catalog] ?? null) || trim($catalogs[$catalog]) === '') {
                throw new InvalidArgumentException('Missing owner catalog revision.');
            }
        }
        if ($catalogs['payment_methods'] !== $catalogVersion) {
            throw new InvalidArgumentException('Unverified adopted payment method catalog.');
        }
        $methods = $choices['methods'];
        foreach ($methods as $code => $flags) {
            if (!is_string($code) || trim($code) === '' || !in_array($code, $catalogCodes, true) || !is_array($flags)
                || array_diff(array_keys($flags), ['deposit_enabled','withdrawal_enabled','maintenance']) !== []) {
                throw new InvalidArgumentException('Unknown method or method selection.');
            }
            foreach (['deposit_enabled','withdrawal_enabled','maintenance'] as $flag) {
                if (!is_bool($flags[$flag] ?? null)) {
                    throw new InvalidArgumentException('Incomplete method direction or maintenance selection.');
                }
            }
        }
        $settings = $choices['settings'] + $profile['settings_defaults'];
        if (!is_string($settings['timezone'] ?? null) || !in_array($settings['timezone'], DateTimeZone::listIdentifiers(DateTimeZone::ALL_WITH_BC), true)
            || !is_int($settings['agent_action_sla_seconds'] ?? null) || $settings['agent_action_sla_seconds'] < 1
            || StoredInstant::tryParse($settings['effective_from'] ?? null) === null || $settings['version'] !== 1) {
            throw new InvalidArgumentException('Missing or invalid prospective initial settings.');
        }
        foreach ($profile['settings_defaults'] as $name => $default) {
            $value = $settings[$name];
            $minimum = in_array($name, ['max_reassignments','min_hold_headroom_seconds','player_withdrawal_cancels_per_day'], true) ? 0 : 1;
            if ((is_bool($default) && !is_bool($value)) || (is_int($default) && (!is_int($value) || $value < $minimum))) {
                throw new InvalidArgumentException('Invalid typed setting: '.$name);
            }
        }
        $known = ['timezone', 'effective_from', 'agent_action_sla_seconds', ...array_keys($profile['settings_defaults'])];
        foreach ($additionalSettingTypes as $field => $type) {
            if (!is_string($field) || preg_match('/\A[a-z][a-z0-9_]*\z/', $field) !== 1
                || in_array($field, [...$known, 'tenant_id','id','created_at','updated_at','updated_by'], true)
                || !in_array($type, ['int','?int','bool','?bool','string','?string'], true) || !array_key_exists($field, $settings)) {
                throw new InvalidArgumentException('Invalid or missing owner-defined setting.');
            }
            $value = $settings[$field];
            if (!(str_starts_with($type, '?') && $value === null) && get_debug_type($value) !== ltrim($type, '?')) {
                throw new InvalidArgumentException('Selected value disagrees with its owner-defined type.');
            }
        }
        if (array_diff(array_keys($settings), $known, array_keys($additionalSettingTypes)) !== []) {
            throw new InvalidArgumentException('Unregistered additional configuration field.');
        }
        $reasons = $choices['editable_reasons'];
        $method = $reasons['method_unavailable'] ?? null;
        $outage = $reasons['network_outage'] ?? null;
        if (!is_array($method) || !is_array($outage) || array_diff(array_keys($reasons), ['method_unavailable','network_outage']) !== []
            || array_diff(array_keys($method), ['code','category','performance_impact']) !== []
            || array_diff(array_keys($outage), ['code','action']) !== [] || !is_string($method['code'] ?? null) || !is_string($outage['code'] ?? null)
            || trim($method['code']) !== $method['code'] || trim($outage['code']) !== $outage['code']
            || in_array($method['code'], $profile['protected_reason_codes'], true) || in_array($outage['code'], $profile['protected_reason_codes'], true)
            || !in_array($method['category'] ?? null, ['AGENT','EXTERNAL'], true)
            || !in_array($method['performance_impact'] ?? null, ['NONE','NEGATIVE'], true)
            || !in_array($outage['action'] ?? null, ['REDIRECT','CANCEL'], true)) {
            throw new InvalidArgumentException('Missing or invalid tenant reason choices.');
        }
        $expectedReasons = [
            $method['code'] => ['action'=>'REDIRECT', 'category'=>$method['category'], 'performance_impact'=>$method['performance_impact']],
            $outage['code'] => ['action'=>$outage['action'], 'category'=>'EXTERNAL', 'performance_impact'=>'NONE'],
        ];
        foreach ($choices['branding'] as $field => $value) {
            if (!in_array($field, TenantSeedIntent::BRANDING_FIELDS, true) || ($value !== null && (!is_string($value) || strip_tags($value) !== $value))) {
                throw new InvalidArgumentException('Invalid structured branding selection.');
            }
        }
        return new TenantSeedIntent($binding, $reference, $profile['version'], $method['code'], $outage['code'],
            array_keys($methods), $settings, $choices['branding'], $expectedReasons, $methods, $catalogs, prospective: true);
    }
}
