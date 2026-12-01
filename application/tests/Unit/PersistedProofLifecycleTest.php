<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Tenancy\TenantContext;
use App\Modules\Files\Application\PersistedProofReader;
use App\Modules\Files\Domain\ValueObjects\ProofLifecycle;
use App\Modules\Files\Domain\ValueObjects\ProofScanResult;
use App\Modules\Files\Domain\ValueObjects\ProofStorageVersion;
use DateTimeImmutable;
use DomainException;
use InvalidArgumentException;
use LogicException;
use PHPUnit\Framework\Attributes\DataProvider;
use PHPUnit\Framework\TestCase;
use RuntimeException;

final class PersistedProofLifecycleTest extends TestCase
{
    private TenantContext $context;
    private ProofStorageVersion $object;
    private string $bytes;
    private PersistedProofReader $reader;
    private const UUID = '606bf334-210c-434f-ac11-052890072249';

    protected function setUp(): void
    {
        $this->context = new TenantContext();
        $this->context->bind(7);
        $this->object = $this->object();
        $this->bytes = str_repeat("a\0b", 23000);
        $this->reader = new PersistedProofReader($this->context, 'test', function (string $key, string $version) {
            self::assertSame('test/proof/t7/2026/07/funding_request/27/'.self::UUID, $key);
            self::assertSame('store-v1', $version);
            $stream = fopen('php://memory','w+b');
            fwrite($stream, $this->bytes);
            rewind($stream);
            return $stream;
        });
    }

    private function object(string $env = 'test', string $type = 'funding_request', string $uuid = self::UUID): ProofStorageVersion
    {
        return new ProofStorageVersion($this->context->current(), $env, $type, 27, new DateTimeImmutable('2026-08-01T01:00:00+02:00'), $uuid, 'store-v1');
    }

    public function test_completion_replay_scanning_quarantine_and_expiry_preserve_the_persisted_receipt(): void
    {
        $size = strlen($this->bytes);
        $receipt = $this->reader->complete($this->object,$size,$size);
        self::assertSame(hash('sha256',$this->bytes), $receipt->digest());
        self::assertSame($receipt, $this->reader->complete($this->object,$size,$size,$receipt));
        $new = ProofLifecycle::completed($receipt);
        self::assertFalse($new->availableFor($receipt));
        $pending = $this->reader->scan($this->object,$size,$size,$new, fn () => ProofScanResult::ScannerUnavailable);
        self::assertSame($new, $pending);
        $clean = $this->reader->scan($this->object,$size,$size,$pending, function ($stream) {
            self::assertSame($this->bytes,stream_get_contents($stream));
            return ProofScanResult::Passed;
        });
        self::assertTrue($clean->availableFor($receipt));
        self::assertSame($clean,$clean->scanned($receipt,ProofScanResult::Passed));
        $rejected = $this->reader->scan($this->object,$size,$size,$clean, function ($stream) {
            fwrite($stream,'x');
            return ProofScanResult::Passed;
        });
        self::assertSame('QUARANTINED',$rejected->status);
        self::assertSame($rejected, $rejected->scanned($receipt,ProofScanResult::Passed));
        self::assertSame('QUARANTINED',$new->scanned($receipt,ProofScanResult::Failed)->status);
        $gone = $clean->expired($receipt);
        self::assertFalse($gone->availableFor($receipt));
        self::assertSame($receipt,$gone->receipt);
        self::assertSame($gone,$gone->scanned($receipt, ProofScanResult::Passed));
        self::assertSame($gone,$gone->expired($receipt));
        $this->bytes[0] = 'z';
        $this->expectException(DomainException::class);
        $this->reader->complete($this->object,$size,$size,$receipt);
    }

    public function test_late_scanner_observes_expired_receipt_without_opening_the_removed_object(): void
    {
        $receipt = $this->reader->complete($this->object,strlen($this->bytes),strlen($this->bytes));
        $expired = ProofLifecycle::completed($receipt)->expired($receipt);
        $unavailable = static function () { self::fail('Expired object was accessed.'); };
        $reader = new PersistedProofReader($this->context,'test',$unavailable);
        self::assertSame($expired,$reader->scan($this->object,strlen($this->bytes),strlen($this->bytes),$expired,$unavailable));
        $this->expectException(DomainException::class);
        $reader->scan($this->object(type: 'deposit'),strlen($this->bytes),strlen($this->bytes),$expired,$unavailable);
    }

    public function test_different_immutable_content_cannot_be_scanned_as_the_old_version(): void
    {
        $size = strlen($this->bytes);
        $receipt = $this->reader->complete($this->object,$size,$size);
        $this->bytes[0] = 'z';
        $this->expectException(DomainException::class);
        $this->reader->scan($this->object,$size,$size,ProofLifecycle::completed($receipt),
            static function () { self::fail('Scanner should not receive another version.'); });
    }

    public static function wrongScope(): iterable
    {
        yield ['test/other','deposit',self::UUID];
        yield ['other','deposit',self::UUID];
        yield ['test','export',self::UUID];
        yield ['test','deposit','../foreign.png'];
    }

    #[DataProvider('wrongScope')]
    public function test_wrong_environment_class_or_key_fails_before_storage(string $env, string $type, string $uuid): void
    {
        $this->expectException(InvalidArgumentException::class);
        $this->reader->complete($this->object($env,$type,$uuid),1,1);
    }

    public function test_write_once_key_can_include_an_owner_recorded_extension_but_not_a_second_path(): void
    {
        $period = new DateTimeImmutable('2026-08-01T00:00:00Z');
        $file = new ProofStorageVersion($this->context->current(),'test','funding_request',27,$period,self::UUID,'store-v1','png');
        self::assertSame('test/proof/t7/2026/08/funding_request/27/'.self::UUID.'.png',$file->key);
        $this->expectException(InvalidArgumentException::class);
        new ProofStorageVersion($this->context->current(),'test','funding_request',27,$period,self::UUID,'store-v1','png/other');
    }

    public function test_old_execution_binding_cannot_read_even_when_tenant_number_is_reused(): void
    {
        $this->context->clear();
        $this->context->bind(7);
        $this->expectException(LogicException::class);
        $this->reader->complete($this->object,1,1);
    }

    public static function wrongSize(): iterable
    {
        yield [68999,70000,RuntimeException::class];
        yield [69001,70000,RuntimeException::class];
        yield [69000,68999,InvalidArgumentException::class];
    }

    #[DataProvider('wrongSize')]
    public function test_length_is_verified_against_persisted_bytes_and_class_cap(int $size, int $cap, string $exception): void
    {
        $this->expectException($exception);
        $this->reader->complete($this->object,$size,$cap);
    }

    public function test_scanner_rebinding_discards_its_result(): void
    {
        $size = strlen($this->bytes);
        $receipt = $this->reader->complete($this->object,$size,$size);
        $this->expectException(LogicException::class);
        $this->reader->scan($this->object,$size,$size,ProofLifecycle::completed($receipt),function () {
            $this->context->clear();
            $this->context->bind(7);
            return ProofScanResult::Passed;
        });
    }
}
