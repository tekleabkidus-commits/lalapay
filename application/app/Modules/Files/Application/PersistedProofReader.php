<?php

declare(strict_types=1);

namespace App\Modules\Files\Application;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Files\Domain\ValueObjects\ProofLifecycle;
use App\Modules\Files\Domain\ValueObjects\ProofScanResult;
use App\Modules\Files\Domain\ValueObjects\ProofStorageVersion;
use App\Modules\Files\Domain\ValueObjects\SealedEvidenceVersion;
use Closure;
use DomainException;
use InvalidArgumentException;
use RuntimeException;

/** Reads already validated, persisted proof through the owning, version-specific storage adapter. */
final readonly class PersistedProofReader
{
    /**
     * @param Closure(string, string): resource $openStoredVersion Opens the exact key and version at byte zero.
     * The returned stream belongs to this reader.
     */
    public function __construct(private TenantContext $context, private string $environment, private Closure $openStoredVersion) {}

    public function complete(
        ProofStorageVersion $object, int $storedSize, int $maximumBytes, ?SealedEvidenceVersion $prior = null,
    ): SealedEvidenceVersion {
        $receipt = $this->read($object, $storedSize, $maximumBytes, null);
        if ($prior !== null && !$prior->matches($receipt)) {
            throw new DomainException('Repeated completion does not match the first sealed receipt.');
        }
        return $prior ?? $receipt;
    }

    /**
     * The scanner receives a private copy of the exact bytes hashed by the reader. Storage cannot be rewritten here.
     * @param Closure(resource): ProofScanResult $scan
     */
    public function scan(
        ProofStorageVersion $object, int $storedSize, int $maximumBytes, ProofLifecycle $record, Closure $scan,
    ): ProofLifecycle {
        if ($record->status === 'EXPIRED') {
            $this->validateScope($object, $storedSize, $maximumBytes);
            if (!$record->receipt->matches($object->receipt($record->receipt->digest()))) {
                throw new DomainException('Expired receipt belongs to a different object version.');
            }
            return $record;
        }
        $copy = fopen('php://memory', 'w+b');
        if ($copy === false) {
            throw new RuntimeException('Cannot open the scanner input.');
        }
        try {
            $receipt = $this->read($object, $storedSize, $maximumBytes, $copy);
            if (!$record->receipt->matches($receipt) || !rewind($copy)) {
                throw new DomainException('Scanner input does not match the sealed receipt.');
            }
            $verdict = $scan($copy);
            $this->context->assertBinding($object->tenant);
            if (!is_resource($copy) || !rewind($copy)) {
                throw new RuntimeException('Scanner did not return an intact input and verdict.');
            }
            $digest = hash_init('sha256');
            $length = hash_update_stream($digest, $copy, $storedSize + 1);
            $fingerprint = $object->receipt(hash_final($digest));
            if ($length !== $storedSize || !$receipt->matches($fingerprint)) {
                $verdict = ProofScanResult::RequiresRewrite;
            }
            return $record->scanned($receipt, $verdict);
        } finally {
            if (is_resource($copy)) {
                fclose($copy);
            }
        }
    }

    /** @param resource|null $copy */
    private function read(ProofStorageVersion $object, int $storedSize, int $maximumBytes, mixed $copy): SealedEvidenceVersion
    {
        $this->validateScope($object, $storedSize, $maximumBytes);
        $stream = ($this->openStoredVersion)($object->key, $object->storageVersion);
        if (!is_resource($stream) || get_resource_type($stream) !== 'stream') {
            throw new RuntimeException('Stored proof version unavailable.');
        }
        try {
            $this->context->assertBinding($object->tenant);
            $position = ftell($stream);
            if ($position !== false && $position !== 0) {
                throw new RuntimeException('Persisted proof stream did not begin at byte zero.');
            }
            $digest = hash_init('sha256');
            $length = 0;
            while (!feof($stream)) {
                $bytes = fread($stream, min(65536, max(1, $storedSize - $length + 1)));
                if ($bytes === false || ($bytes === '' && !feof($stream)) || strlen($bytes) > $storedSize - $length) {
                    throw new RuntimeException('Incomplete or oversized stored proof.');
                }
                if ($copy !== null && fwrite($copy, $bytes) !== strlen($bytes)) {
                    throw new RuntimeException('Cannot prepare complete scanner input.');
                }
                hash_update($digest, $bytes);
                $length += strlen($bytes);
            }
            if ($length !== $storedSize) {
                throw new RuntimeException('Stored proof length disagrees with the completed upload.');
            }
            $this->context->assertBinding($object->tenant);
            return $object->receipt(hash_final($digest));
        } finally {
            fclose($stream);
        }
    }

    private function validateScope(ProofStorageVersion $object, int $storedSize, int $maximumBytes): void
    {
        $this->context->assertBinding($object->tenant);
        if ($object->environment !== $this->environment || $storedSize < 1 || $storedSize === PHP_INT_MAX
            || $storedSize > $maximumBytes) {
            throw new InvalidArgumentException('Invalid scope or size for stored proof.');
        }
    }
}
