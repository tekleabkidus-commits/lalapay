<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\JournalAttempt;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderJournalStatus as Status;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\RecoveryCandidate;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\RecoveryCandidatePage;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;
use UnexpectedValueException;

/** One bounded read per page. Periodic sweeps restart at zero to pick up changes behind the cursor. */
final readonly class TenantProviderRecoveryScan
{
    public function __construct(private TenantReadSnapshot $snapshot) {}

    public function page(TenantId $owner, int $integrationId, FinancialAdapterMethod $method, int $afterId,
        int $budget, DateTimeImmutable $asOf, int $timeoutSeconds, int $marginSeconds): RecoveryCandidatePage
    {
        if ($integrationId < 1 || $afterId < 0 || $budget < 1 || $budget === PHP_INT_MAX
            || $timeoutSeconds < 1 || $marginSeconds < 0 || $timeoutSeconds > PHP_INT_MAX - $marginSeconds) {
            throw new InvalidArgumentException('Invalid recovery scan scope, timeout or row budget.');
        }
        return $this->snapshot->run(static function (Connection $db, TenantId $tenant) use ($owner, $integrationId, $method,
            $afterId, $budget, $asOf, $timeoutSeconds, $marginSeconds) {
            if ($tenant !== $owner) {
                throw new InvalidArgumentException('Recovery scan requires its current tenant binding.');
            }
            $rows = $db->select(<<<'SQL'
                SELECT id, operation_type, status, attempt_count, last_attempt_at, created_at FROM public.provider_operations
                WHERE tenant_id = ? AND integration_id = ? AND operation_type = ?
                  AND status IN ('PENDING','AMBIGUOUS','IN_FLIGHT') AND id > ? ORDER BY id LIMIT ?
                SQL, [$tenant->value, $integrationId, $method->value, $afterId, $budget + 1], false);
            $lastId = $afterId;
            $candidates = [];
            foreach ($rows as $position => $row) {
                $id = filter_var($row->id, FILTER_VALIDATE_INT, ['options' => ['min_range' => 1]]);
                if ($id === false || (string) $id !== (string) $row->id || $id <= $lastId || $row->operation_type !== $method->value) {
                    throw new UnexpectedValueException('Invalid recovery journal identity.');
                }
                if ($position === $budget) {
                    return new RecoveryCandidatePage($candidates, $lastId);
                }
                $lastId = $id;
                $status = is_string($row->status) ? Status::tryFrom($row->status) : null;
                $count = filter_var($row->attempt_count, FILTER_VALIDATE_INT);
                if ($count === false || (string) $count !== (string) $row->attempt_count || $status === null) {
                    throw new UnexpectedValueException('Invalid recovery journal markers.');
                }
                $attempt = new JournalAttempt($status, $count, $row->last_attempt_at === null ? null : StoredInstant::parse($row->last_attempt_at));
                $createdAt = StoredInstant::parse($row->created_at);
                if ($attempt->lastAttemptAt !== null && $attempt->lastAttemptAt < $createdAt) {
                    throw new UnexpectedValueException('The provider attempt predates its Phase A journal row.');
                }
                if ($createdAt > $asOf || ($attempt->lastAttemptAt !== null && $attempt->lastAttemptAt > $asOf)) {
                    continue;
                }
                if ($status === Status::Pending || $status === Status::Ambiguous || $attempt->isStaleInFlight($asOf, $timeoutSeconds, $marginSeconds)) {
                    $candidates[] = new RecoveryCandidate($owner, $integrationId, $method, $id, $attempt, $createdAt);
                }
            }
            return new RecoveryCandidatePage($candidates, null);
        });
    }
}
