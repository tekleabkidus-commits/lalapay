<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use App\Kernel\Tenancy\TenantId;
use DateTimeImmutable;
use DateTimeZone;
use InvalidArgumentException;

/** Offline interpretation of the two primary-database observations required by database/01 §10. */
final readonly class FinancialEventTime
{
    private function __construct(public TenantId $tenant, public DateTimeImmutable $instant) {}

    public static function fromDatabaseObservations(
        TenantId $admittedTenant,
        DateTimeImmutable $postLockClock,
        TenantId $checkpointTenant,
        DateTimeImmutable|ReportCheckpointFloor $safeThrough,
    ): self {
        if ($admittedTenant->value !== $checkpointTenant->value) {
            throw new InvalidArgumentException('Admission checkpoint belongs to another tenant.');
        }

        $instant = $safeThrough === ReportCheckpointFloor::Bootstrap ? $postLockClock : max($postLockClock, $safeThrough);

        return new self($admittedTenant, $instant->setTimezone(new DateTimeZone('UTC')));
    }
}
