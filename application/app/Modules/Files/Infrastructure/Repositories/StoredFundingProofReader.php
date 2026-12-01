<?php

declare(strict_types=1);

namespace App\Modules\Files\Infrastructure\Repositories;

use App\Kernel\Financial\TenantReadSnapshot;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Files\Application\Contracts\FundingProofObservation;
use App\Modules\Files\Application\Contracts\FundingProofReader;
use App\Modules\Files\Application\PersistedProofReader;
use App\Modules\Files\Domain\ValueObjects\FundingProofFile;
use Closure;
use DateTimeImmutable;
use Illuminate\Database\Connection;

/** backend/09 §§4–7. The adapter resolves the authoritative row by tenant, entity and exact write-once key. */
final readonly class StoredFundingProofReader implements FundingProofReader
{
    /** @param Closure(Connection,TenantId,int,string): ?FundingProofFile $storedRow */
    public function __construct(
        private TenantReadSnapshot $snapshot, private string $environment, private PersistedProofReader $bytes,
        private Closure $storedRow, private int $maximumBytes,
    ) {}

    public function observe(
        Connection $db, TenantId $tenant, int $requestId, string $key, string $digest,
        DateTimeImmutable $submittedAt, DateTimeImmutable $asOf,
    ): ?FundingProofObservation {
        $this->snapshot->assertActive($db, $tenant);
        $file = ($this->storedRow)($db, $tenant, $requestId, $key);
        $this->snapshot->assertActive($db, $tenant);
        if ($file === null || $file->object->key !== $key || $file->object->environment !== $this->environment
            || $file->object->tenant !== $tenant || $file->object->entityType !== 'funding_request'
            || $file->object->entityId !== $requestId || !hash_equals($file->digest, $digest)
            || $file->size < 1 || $file->size > $this->maximumBytes || $file->completedAt > $submittedAt || $submittedAt > $asOf) {
            return null;
        }
        $sealed = $file->object->receipt($digest);
        $pending = $file->scanStatus === 'PENDING' && $file->scanned === null && $file->scannedAt === null;
        $scanned = $file->scanned !== null && $file->scanned->matches($sealed)
            && $file->scannedAt !== null && $file->completedAt <= $file->scannedAt && $file->scannedAt <= $asOf;
        $passed = $scanned && $file->scanStatus === 'PASSED';
        $failed = $scanned && $file->scanStatus === 'FAILED';
        if ($file->status === 'EXPIRED') {
            if ($file->expiredAt === null || $file->expiredAt < ($file->scannedAt ?? $file->completedAt)
                || $file->expiredAt > $asOf || (!$passed && !$failed && !$pending)) {
                return null;
            }
        } else {
            if ($file->expiredAt !== null || !match ($file->status) {
                'AVAILABLE' => $passed, 'QUARANTINED' => $failed, 'UPLOADED' => $pending, default => false,
            }) {
                return null;
            }
            $this->bytes->complete($file->object, $file->size, $this->maximumBytes, $sealed);
        }
        $this->snapshot->assertActive($db, $tenant);
        return new FundingProofObservation($file->status, $passed ? $file->scannedAt : null,
            $failed ? $file->scannedAt : null, $file->expiredAt);
    }
}
