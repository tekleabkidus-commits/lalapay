<?php

declare(strict_types=1);

namespace App\Modules\Reporting\Infrastructure\Repositories;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Tenancy\Application\Contracts\SeedObservation;
use App\Kernel\Clock\StoredInstant;
use Illuminate\Database\Connection;

/** Read bootstrap/advanced identities only. Neither result establishes published scope coverage. */
final class ReportCheckpointSeedReader
{
    public function inspect(Connection $db, TenantId $tenant): SeedObservation
    {
        $rows = $db->select(<<<'SQL'
            SELECT cp.safe_through, cp.generation, cp.latest_capture_id, c.id AS capture_id,
                   c.checkpoint_generation, c.horizon
            FROM public.report_closure_checkpoints cp
            LEFT JOIN public.report_captures c ON c.tenant_id = cp.tenant_id AND c.id = cp.latest_capture_id
            WHERE cp.tenant_id = ? LIMIT 2
            SQL, [$tenant->value], false);
        if ($rows === []) {
            return $db->table('public.report_captures')->where('tenant_id', $tenant->value)->useWritePdo()->exists()
                ? SeedObservation::Inconsistent : SeedObservation::Absent;
        }
        if (count($rows) !== 1) {
            return SeedObservation::Inconsistent;
        }
        $row = $rows[0];
        $generation = filter_var($row->generation, FILTER_VALIDATE_INT, ['options' => ['min_range' => 0]]);
        if ($generation === false) {
            return SeedObservation::Malformed;
        }
        if ($generation === 0) {
            if ($row->safe_through !== '-infinity' || $row->latest_capture_id !== null) {
                return SeedObservation::Inconsistent;
            }
            return $db->table('public.report_captures')->where('tenant_id', $tenant->value)->useWritePdo()->exists()
                ? SeedObservation::Inconsistent : SeedObservation::Verified;
        }
        if (!is_string($row->latest_capture_id) || preg_match('/\A[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\z/i', $row->latest_capture_id) !== 1) {
            return SeedObservation::Malformed;
        }
        if ($row->capture_id !== $row->latest_capture_id || (string) $row->checkpoint_generation !== (string) $generation) {
            return SeedObservation::Inconsistent;
        }
        $horizon = StoredInstant::tryParse($row->horizon);
        $safeThrough = StoredInstant::tryParse($row->safe_through);
        if ($horizon === null || $safeThrough === null) {
            return SeedObservation::Malformed;
        }
        return $horizon == $safeThrough ? SeedObservation::Advanced : SeedObservation::Inconsistent;
    }
}
