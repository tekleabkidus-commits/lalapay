<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Modules\Tenancy\Application\Contracts\TenantSeedIntent;
use Illuminate\Database\Connection;

/** Compare source §47's three editable templates. The owner identifies the two codes absent from the spec. */
final readonly class DefaultReasonSeedReader
{
    public function __construct(private ?TenantSeedIntent $intent) {}

    public function inspect(Connection $db, TenantId $tenant): SeedObservation
    {
        $intent = $this->intent?->belongsTo($tenant) ? $this->intent : null;
        $codes = array_values(array_filter(['AGENT_UNABLE_TO_PROCESS', $intent?->methodUnavailableReasonCode,
            $intent?->networkOutageReasonCode], static fn (?string $code): bool => $code !== null));
        $rows = $db->table('public.tenant_withdrawal_reasons')->where('tenant_id', $tenant->value)
            ->whereIn('code', $codes)->useWritePdo()->get(['code', 'active', 'version', 'protected_by_saas', 'category', 'action', 'performance_impact']);
        $seen = [];
        $edited = false;
        foreach ($rows as $row) {
            if (isset($seen[$row->code]) || !in_array($row->protected_by_saas, [false, 0, '0'], true)) {
                return SeedObservation::Inconsistent;
            }
            $version = filter_var($row->version, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
            if ($version === false || !in_array($row->active, [true, false, 0, 1, '0', '1'], true)
                || !in_array($row->action, ['REDIRECT', 'CANCEL'], true) || !in_array($row->performance_impact, ['NONE', 'NEGATIVE'], true)
                || !is_string($row->category) || trim($row->category) === '') {
                return SeedObservation::Malformed;
            }
            $seen[$row->code] = true;
            if ($version > 1) {
                $edited = true;
                continue; // Current editable values cannot prove the seed's historical defaults.
            }
            $valid = match ($row->code) {
                'AGENT_UNABLE_TO_PROCESS' => $row->action === 'REDIRECT' && $row->category === 'AGENT' && $row->performance_impact === 'NEGATIVE',
                $intent?->methodUnavailableReasonCode => $row->action === 'REDIRECT' && in_array($row->category, ['AGENT', 'EXTERNAL'], true),
                $intent?->networkOutageReasonCode => $row->category === 'EXTERNAL' && $row->performance_impact === 'NONE',
                default => false,
            };
            $choice = $intent?->reasonChoices[$row->code] ?? null;
            if ($choice !== null && (($choice['category'] ?? null) !== $row->category || ($choice['action'] ?? null) !== $row->action
                || ($choice['performance_impact'] ?? null) !== $row->performance_impact)) {
                return SeedObservation::Inconsistent;
            }
            if (!$valid || !in_array($row->active, [true, 1, '1'], true)) {
                return SeedObservation::Inconsistent;
            }
        }

        if (count($codes) !== 3) {
            return SeedObservation::Unverified;
        }
        if ($seen === []) {
            return SeedObservation::Absent;
        }
        if (count($seen) !== 3 || $edited) {
            return SeedObservation::Incomplete;
        }
        return SeedObservation::Verified;
    }
}
