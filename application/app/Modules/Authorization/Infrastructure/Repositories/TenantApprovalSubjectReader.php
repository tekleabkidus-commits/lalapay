<?php

declare(strict_types=1);

namespace App\Modules\Authorization\Infrastructure\Repositories;

use App\Kernel\Clock\Clock;
use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantContext;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalAction;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalBinding;
use Illuminate\Database\Connection;
use PDO;

/** Stored approval evidence only. The writer must lock, recheck current eligibility and consume in-commit. */
final readonly class TenantApprovalSubjectReader
{
    public function __construct(private Connection $connection, private TenantContext $context) {}

    public function matchesRecordedApproval(
        string $publicRef, ApprovalBinding $expected, int $makerId, int $checkerId, Clock $clock,
    ): bool {
        $this->context->assertBinding($expected->tenant);
        if (min($makerId, $checkerId) < 1 || $makerId === $checkerId
            || preg_match('/\A[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}\z/i', $publicRef) !== 1) {
            return false;
        }

        return (new TenantReadSnapshot($this->connection, $this->context))->run(
            static function (Connection $primary) use ($expected, $publicRef, $makerId, $checkerId, $clock): bool {
                $ref = strtolower($publicRef);
                $query = $primary->getPdo()->prepare(<<<'SQL'
                    SELECT id, public_ref, action_type, resource_type, resource_id, payload_hash,
                           initiated_by, approved_by, status, created_at, decided_at, executed_at
                    FROM public.dual_approval_requests
                    WHERE tenant_id = ? AND public_ref = ?
                    LIMIT 2
                    SQL);
                $query->execute([$expected->tenant->value, $ref]);
                try {
                    $row = $query->fetch(PDO::FETCH_ASSOC);
                    if ($row === false || $query->fetch(PDO::FETCH_ASSOC) !== false || $row['public_ref'] !== $ref
                        || $row['status'] !== 'APPROVED' || $row['executed_at'] !== null
                        || (string) $row['initiated_by'] !== (string) $makerId || (string) $row['approved_by'] !== (string) $checkerId
                        || !is_string($row['action_type']) || ApprovalAction::tryFrom($row['action_type']) !== $expected->action
                        || !is_string($row['resource_type']) || trim($row['resource_type']) === ''
                        || !is_string($row['payload_hash']) || preg_match('/\A[a-f0-9]{64}\z/', $row['payload_hash']) !== 1) {
                        return false;
                    }
                    $id = self::positiveId($row['id']);
                    $subject = self::positiveId($row['resource_id']);
                    $created = StoredInstant::tryParse($row['created_at']);
                    $decided = StoredInstant::tryParse($row['decided_at']);
                    if ($id === null || $subject === null || $created === null || $decided === null
                        || $decided < $created || $decided > $clock->now()) {
                        return false;
                    }
                    $observed = new ApprovalBinding($expected->tenant, $id, $expected->action,
                        $row['resource_type'], $subject, $row['payload_hash']);
                    return $expected->matches($observed);
                } finally {
                    $query->closeCursor();
                }
            }
        );
    }

    private static function positiveId(mixed $value): ?int
    {
        if (!is_int($value) && !is_string($value)) {
            return null;
        }
        $id = filter_var($value, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
        return $id === false || (string) $id !== (string) $value ? null : $id;
    }
}
