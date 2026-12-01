<?php

declare(strict_types=1);

namespace App\Modules\Tenancy\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use DateTimeZone;
use Illuminate\Database\Connection;

final readonly class TenantConfigurationSeedReader
{
    /** database/02 §6 and the R-005 typed-settings addendum. */
    private const INTEGER_MINIMUMS = [
        'deposit_expiry_seconds' => 1, 'agent_action_sla_seconds' => 1, 'max_reassignments' => 0,
        'player_withdrawal_cancels_per_day' => 0, 'funding_request_review_sla_seconds' => 1,
        'min_hold_headroom_seconds' => 0, 'withdrawal_accept_sla_seconds' => 1, 'withdrawal_processing_sla_seconds' => 1,
        'withdrawal_routing_retry_seconds' => 1, 'withdrawal_routing_max_window_seconds' => 1,
    ];

    /** Offline storage mapping for the optional structured fields in Spec §4.1. */
    private const BRANDING_FIELDS = [
        'brand_name', 'short_name', 'primary_logo', 'secondary_logo', 'light_mode_logo', 'dark_mode_logo', 'favicon',
        'pwa_app_icon', 'primary_color', 'secondary_color', 'accent_color', 'background_color', 'text_color',
        'login_background', 'login_title', 'login_subtitle', 'backoffice_display_name', 'agent_portal_display_name',
        'support_telegram_link', 'support_phone', 'support_email', 'languages', 'currency', 'timezone',
        'date_time_format', 'number_format', 'notification_branding',
    ];

    public function __construct(private ?TenantSeedIntent $intent) {}

    public function branding(Connection $db, TenantId $tenant): SeedObservation
    {
        $rows = $db->select('SELECT * FROM public.tenant_branding WHERE tenant_id = ? LIMIT 2', [$tenant->value], false);
        if ($rows === []) {
            return SeedObservation::Absent;
        }
        if (count($rows) !== 1) {
            return SeedObservation::Inconsistent;
        }
        $fields = (array) $rows[0];
        unset($fields['id'], $fields['tenant_id'], $fields['created_at'], $fields['updated_at']);
        foreach ($fields as $value) {
            if ($value !== null && (!is_string($value) || strip_tags($value) !== $value)) {
                return SeedObservation::Malformed;
            }
        }
        $expected = $this->intent?->belongsTo($tenant) ? $this->intent->branding : null;
        if ($expected === null || $fields === []) {
            return SeedObservation::Unverified;
        }
        if (array_diff(array_keys($fields), self::BRANDING_FIELDS) !== [] ||
            array_filter($fields, static fn (?string $value): bool => $value !== null && trim($value) !== '') === []) {
            return SeedObservation::Incomplete;
        }
        ksort($fields);
        ksort($expected);
        // A changed current branding record may reflect a legitimate customization. Never propose overwriting it.
        return $expected === $fields ? SeedObservation::Verified : SeedObservation::Incomplete;
    }

    public function settings(Connection $db, TenantId $tenant): SeedObservation
    {
        $current = $db->select('SELECT * FROM public.tenant_settings WHERE tenant_id = ? LIMIT 2', [$tenant->value], false);
        $history = $db->select(<<<'SQL'
            SELECT * FROM public.tenant_settings_history WHERE tenant_id = ? ORDER BY effective_from, id LIMIT 2
            SQL, [$tenant->value], false);
        if ($current === [] && $history === []) {
            return SeedObservation::Absent;
        }
        if ($current === [] || $history === []) {
            return SeedObservation::Incomplete;
        }
        if (count($current) !== 1 || (isset($history[1]) && ($history[1]->effective_from === $history[0]->effective_from
            || $history[1]->version === $history[0]->version))) {
            return SeedObservation::Inconsistent;
        }
        $initial = (array) $history[0];
        $initialInstant = StoredInstant::tryParse($initial['effective_from'] ?? null);
        if ($initialInstant === null) {
            return SeedObservation::Malformed;
        }
        $required = ['timezone', 'funding_full_cashout_only', ...array_keys(self::INTEGER_MINIMUMS)];
        if (array_diff($required, array_keys((array) $current[0])) !== [] || array_diff($required, array_keys($initial)) !== []) {
            return SeedObservation::Incomplete;
        }
        foreach (['version' => 1, ...self::INTEGER_MINIMUMS] as $field => $min) {
            if (filter_var($initial[$field] ?? null, FILTER_VALIDATE_INT, ['options' => ['min_range' => $min]]) === false) {
                return SeedObservation::Malformed;
            }
        }
        if (!is_string($initial['timezone'] ?? null) || !in_array($initial['timezone'], DateTimeZone::listIdentifiers(DateTimeZone::ALL_WITH_BC), true)
            || !in_array($initial['funding_full_cashout_only'] ?? null, [true, false, 1, 0, '1', '0'], true)) {
            return SeedObservation::Malformed;
        }
        $fields = array_diff_key((array) $current[0], array_flip(['tenant_id', 'id', 'created_at', 'updated_at', 'updated_by']));
        if (!isset($fields['version'])) {
            return SeedObservation::Incomplete;
        }
        $atVersion = $db->select('SELECT * FROM public.tenant_settings_history WHERE tenant_id = ? AND version = ? LIMIT 2',
            [$tenant->value, $fields['version']], false);
        if (count($atVersion) !== 1) {
            return SeedObservation::Inconsistent;
        }
        $currentHistory = (array) $atVersion[0];
        foreach ($fields as $name => $value) {
            if (!array_key_exists($name, $currentHistory)) {
                return SeedObservation::Incomplete;
            }
            if ($currentHistory[$name] !== $value) {
                return SeedObservation::Inconsistent;
            }
        }
        $expected = $this->intent?->belongsTo($tenant) ? $this->intent->settings : null;
        if ($expected === null) {
            return SeedObservation::Unverified;
        }
        // Original version and boundary come from the accepted seed record. Current edits never replace them.
        $required = array_unique([...array_keys($fields), 'effective_from', ...$required]);
        if (array_diff($required, array_keys($expected)) !== []) {
            return SeedObservation::Incomplete;
        }
        foreach ($expected as $name => $value) {
            if (!array_key_exists($name, $initial)) {
                return SeedObservation::Incomplete;
            }
            $stored = $initial[$name];
            $matches = match (true) {
                $name === 'effective_from' => $initialInstant == StoredInstant::tryParse($value),
                is_bool($value) => in_array($stored, $value ? [true, 1, '1'] : [false, 0, '0'], true),
                is_int($value) => $stored === $value || $stored === (string) $value,
                default => $stored === $value,
            };
            if (!$matches) {
                return SeedObservation::Inconsistent;
            }
        }
        return SeedObservation::Verified;
    }
}
