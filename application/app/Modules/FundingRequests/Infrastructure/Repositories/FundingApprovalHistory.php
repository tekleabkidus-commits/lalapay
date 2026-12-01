<?php

declare(strict_types=1);

namespace App\Modules\FundingRequests\Infrastructure\Repositories;

use App\Kernel\Clock\StoredInstant;
use App\Modules\Files\Application\Contracts\FundingProofObservation;
use DateTimeImmutable;

/** domains/29 §§4,15. Old expired attempts may coexist with a replacement. A live or executed orphan may not. */
final class FundingApprovalHistory
{
    /** @param list<\stdClass> $rows */
    public static function disposition(
        array $rows, ?int $linkedId, string $requestStatus, string $hash, bool $cashout, ?int $reviewer,
        ?int $decider, DateTimeImmutable $created, DateTimeImmutable $updated, ?DateTimeImmutable $executedAt,
        ?FundingProofObservation $proof, DateTimeImmutable $asOf,
    ): ?string {
        $linked = null;
        $previousExpiry = null;
        $seen = [];
        foreach ($rows as $row) {
            $id = StoredFundingValue::id($row->id);
            $maker = StoredFundingValue::id($row->initiated_by);
            $checker = $row->approved_by === null ? null : StoredFundingValue::id($row->approved_by);
            $start = StoredInstant::parse($row->created_at);
            $decision = $row->decided_at === null ? null : StoredInstant::parse($row->decided_at);
            $execution = $row->executed_at === null ? null : StoredInstant::parse($row->executed_at);
            // A separately approved, unspent dual row can advance while the funding request stays APPROVED.
            $decisionLimit = $requestStatus === 'APPROVED' && $id === $linkedId && $row->status === 'APPROVED' ? $asOf : $updated;
            if (isset($seen[$id]) || $linked !== null || $start < $created || $start > $updated
                || ($previousExpiry !== null && $start < $previousExpiry)
                || $row->payload_hash !== $hash || ($proof !== null && !$proof->passedBy($start))
                || $maker === $checker || ($cashout && $reviewer !== null && ($maker === $reviewer || $checker === $reviewer))
                || ($decision !== null && ($decision < $start || $decision > $decisionLimit))) {
                return null;
            }
            if (!match ($row->status) {
                'PENDING' => $checker === null && $decision === null && $execution === null,
                'APPROVED' => $checker !== null && $decision !== null && $execution === null,
                'REJECTED' => $decision !== null && $execution === null,
                'EXPIRED' => $checker === null && $decision !== null && $execution === null,
                'EXECUTED' => $checker !== null && $checker === $decider && $decision !== null
                    && $execution !== null && $execution >= $decision && $execution == $executedAt,
                default => false,
            }) {
                return null;
            }
            $seen[$id] = true;
            if ($id === $linkedId) {
                $linked = $row->status;
            } elseif ($row->status !== 'EXPIRED') {
                return null;
            }
            $previousExpiry = $decision;
        }
        if ($linkedId !== null && $linked === null) {
            return null;
        }
        $result = $linked ?? ($rows === [] ? 'NONE' : 'EXPIRED');
        return match ($requestStatus) {
            'SUBMITTED' => $result === 'NONE' ? $result : null,
            'APPROVED' => in_array($result, ['PENDING','APPROVED'], true) ? $result : null,
            'UNDER_REVIEW' => in_array($result, ['NONE','EXPIRED'], true) ? $result : null,
            'WITHDRAWN','REJECTED' => in_array($result, ['NONE','EXPIRED','REJECTED'], true) ? $result : null,
            'EXECUTED' => $result === 'EXECUTED' || ($linkedId === null && in_array($result, ['NONE','EXPIRED'], true))
                ? $result : null,
            default => null,
        };
    }
}
