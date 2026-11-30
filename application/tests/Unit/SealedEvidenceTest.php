<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Tenancy\TenantId;
use App\Modules\Files\Domain\ValueObjects\EvidenceScanObservation;
use App\Modules\Files\Domain\ValueObjects\SealedEvidenceVersion;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;

final class SealedEvidenceTest extends TestCase
{
    public function test_availability_binds_both_the_stored_and_scanned_versions_to_the_subject(): void
    {
        $original = [TenantId::fromInt(1), 'funding_request', 'request-a', 'file-a', 'v1', hash('sha256', 'proof')];
        $expected = new SealedEvidenceVersion(...$original);
        $available = new EvidenceScanObservation($expected, 'AVAILABLE', 'PASSED', $expected);
        self::assertTrue($available->matchesAvailableVersion($expected));
        foreach ([TenantId::fromInt(2), 'debt_write_off_case', 'request-b', 'file-b', 'v2', hash('sha256', 'changed')] as $index => $value) {
            $different = $original;
            $different[$index] = $value;
            $other = new SealedEvidenceVersion(...$different);
            self::assertFalse($available->matchesAvailableVersion($other));
            self::assertFalse((new EvidenceScanObservation($other, 'AVAILABLE', 'PASSED', $expected))->matchesAvailableVersion($expected));
            self::assertFalse((new EvidenceScanObservation($expected, 'AVAILABLE', 'PASSED', $other))->matchesAvailableVersion($expected));
        }
        foreach ([['UPLOADED', 'PENDING'], ['QUARANTINED', 'FAILED'], ['AVAILABLE', 'PENDING'], ['EXPIRED', 'PASSED']] as [$file, $scan]) {
            self::assertFalse((new EvidenceScanObservation($expected, $file, $scan, $expected))->matchesAvailableVersion($expected));
        }
        self::assertFalse((new EvidenceScanObservation($expected, 'AVAILABLE', 'PASSED', null))->matchesAvailableVersion($expected));
    }

    public function test_malformed_digest_is_rejected_at_the_boundary(): void
    {
        $this->expectException(InvalidArgumentException::class);
        new SealedEvidenceVersion(TenantId::fromInt(1), 'funding_request', 'req', 'file', 'v1', '');
    }
}
