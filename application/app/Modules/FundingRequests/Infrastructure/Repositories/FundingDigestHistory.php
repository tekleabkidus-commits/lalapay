<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Application\Contracts\FundingReviewerAccess;
use DateTimeImmutable;
use Illuminate\Database\Connection;
use InvalidArgumentException;

/** Permanent blocklist and prior outcomes are tenant-wide. Only a finance reviewer may receive the prior-list projection. */
final readonly class FundingDigestHistory
{
    public function __construct(private TenantReadSnapshot $snapshot, private int $maximumRows)
    {
        if ($maximumRows < 1 || $maximumRows === PHP_INT_MAX) {
            throw new InvalidArgumentException('Expected bounded funding proof history.');
        }
    }

    public function isConsistent(Connection $db, TenantId $tenant, int $requestId, string $digest, DateTimeImmutable $asOf): bool
    {
        return $this->priorOutcomes($db, $tenant, $requestId, $digest, $asOf) !== null;
    }

    /** @return list<array{reference:string,status:string,crossAgent:bool,elevatedS22:bool}>|null */
    public function forReviewer(
        FundingReviewerAccess $access, TenantId $binding, string $realm, int $actorId, int $requestId, DateTimeImmutable $asOf,
    ): ?array {
        return $access->forFundingReviewer($binding, $realm, $actorId,
            function (Connection $db, TenantId $tenant) use ($requestId, $asOf): ?array {
                $this->snapshot->assertActive($db, $tenant);
                $rows = $db->select('SELECT proof_digest, proof_object_key, created_at, updated_at FROM public.float_funding_requests WHERE tenant_id=? AND id=? LIMIT 2',
                    [$tenant->value, $requestId], false);
                if (count($rows) !== 1) {
                    return null;
                }
                $created = StoredInstant::tryParse($rows[0]->created_at);
                $updated = StoredInstant::tryParse($rows[0]->updated_at);
                if ($created === null || $updated === null || $created > $updated || $updated > $asOf) {
                    return null;
                }
                $digest = $rows[0]->proof_digest;
                if ($digest === null) {
                    return $rows[0]->proof_object_key === null ? [] : null;
                }
                if (!is_string($rows[0]->proof_object_key) || $rows[0]->proof_object_key === '' || !is_string($digest)
                    || preg_match('/\A[0-9a-f]{64}\z/', $digest) !== 1) {
                    return null;
                }
                try {
                    return $this->priorOutcomes($db, $tenant, $requestId, $digest, $asOf);
                } catch (\UnexpectedValueException) {
                    return null;
                }
            });
    }

    /** @return list<array{reference:string,status:string,crossAgent:bool,elevatedS22:bool}>|null */
    private function priorOutcomes(
        Connection $db, TenantId $tenant, int $requestId, string $digest, DateTimeImmutable $asOf,
    ): ?array {
        $this->snapshot->assertActive($db, $tenant);
        $rows = $db->select(<<<'SQL'
            SELECT id, reference, agent_id, proof_digest, status, created_at, updated_at, rejection_resubmittable
            FROM public.float_funding_requests WHERE tenant_id=? AND proof_digest=? ORDER BY id LIMIT ?
            SQL, [$tenant->value, $digest, $this->maximumRows + 1], false);
        $blocks = $db->select(<<<'SQL'
            SELECT source_request_id, created_at, created_by, proof_digest FROM public.funding_proof_blocklist
            WHERE tenant_id=? AND proof_digest=? LIMIT 2
            SQL, [$tenant->value, $digest], false);
        if (count($rows) > $this->maximumRows || count($blocks) > 1) {
            return null;
        }
        $timeline = [];
        $currentAgent = null;
        $block = $blocks[0] ?? null;
        $blockMatched = false;
        foreach ($rows as $row) {
            $id = StoredFundingValue::id($row->id);
            $agent = StoredFundingValue::id($row->agent_id);
            $created = StoredInstant::parse($row->created_at);
            $updated = StoredInstant::parse($row->updated_at);
            $reusable = StoredFundingValue::flag($row->rejection_resubmittable);
            if (isset($timeline[$id]) || !StoredFundingValue::reference($row->reference) || $row->proof_digest !== $digest
                || $created > $updated || $updated > $asOf || !in_array($row->status,
                    ['SUBMITTED','UNDER_REVIEW','APPROVED','WITHDRAWN','REJECTED','EXECUTED'], true)
                || ($row->status === 'REJECTED') !== ($reusable !== null)) {
                return null;
            }
            if ($reusable === false) {
                if ($blockMatched || $block === null || $block->proof_digest !== $digest
                    || StoredFundingValue::id($block->source_request_id) !== $id
                    || StoredInstant::parse($block->created_at) != $updated) {
                    return null;
                }
                StoredFundingValue::id($block->created_by);
                $blockMatched = true;
            }
            $timeline[$id] = [$created, $updated, $agent, $row->reference, $row->status, $reusable];
            if ($id === $requestId) {
                $currentAgent = $agent;
            }
        }
        if ($currentAgent === null || ($block !== null) !== $blockMatched) {
            return null;
        }
        // Timestamp columns in SQLite fixtures can include different UTC offsets. Compare decoded instants.
        uasort($timeline, static fn (array $a, array $b): int => $a[0] <=> $b[0]);
        $prior = [];
        $seenCurrent = false;
        $availableAfter = null;
        $consumed = false;
        foreach ($timeline as $id => [$created, $updated, $agent, $ref, $status, $reusable]) {
            if ($consumed || ($availableAfter !== null && $created < $availableAfter)) {
                return null;
            }
            if ($id === $requestId) {
                $seenCurrent = true;
            } elseif (!$seenCurrent) {
                $prior[] = ['reference' => $ref, 'status' => $status, 'crossAgent' => $agent !== $currentAgent,
                    'elevatedS22' => $agent !== $currentAgent && $status === 'REJECTED'];
            }
            $consumed = $status !== 'WITHDRAWN' && !($status === 'REJECTED' && $reusable === true);
            $availableAfter = $updated;
        }
        $this->snapshot->assertActive($db, $tenant);
        return $prior;
    }
}
