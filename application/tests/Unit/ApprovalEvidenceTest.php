<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Clock\Clock;
use App\Kernel\Tenancy\TenantId;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalAction;
use App\Modules\Authorization\Domain\ValueObjects\ApprovalBinding;
use App\Modules\Authorization\Domain\ValueObjects\DualApprovalObservation;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermission;
use App\Modules\Authorization\Domain\ValueObjects\TenantStaffPermissions;
use DateTimeImmutable;
use PHPUnit\Framework\TestCase;

final class ApprovalEvidenceTest extends TestCase
{
    public function test_resolution_unions_roles_then_applies_override_and_boundary_in_scoped_tenant_realm(): void
    {
        $tenant = TenantId::fromInt(7);
        $view = TenantStaffPermission::FloatTransferView;
        $key = $view->value;
        foreach ([
            [[[], [$key]], [], [], [$key], true],
            [[], [$key], [], [$key], true],
            [[[$key]], [$key], [$key], [$key], false],
            [[[$key]], [$key], [], [], false],
            [[['OWN', '*']], [], [], [$key], false],
        ] as [$roles, $allows, $denies, $boundary, $eligible]) {
            $grants = new TenantStaffPermissions('TENANT', $tenant, 1, true, true, $roles, $allows, $denies, $boundary);
            self::assertSame($eligible, $grants->holds($tenant, 1, $view));
            self::assertFalse($grants->holds($tenant, 2, $view));
            self::assertFalse($grants->holds(TenantId::fromInt(8), 1, $view));
        }
        foreach (['SAAS', 'AGENT', ''] as $realm) {
            $grants = new TenantStaffPermissions($realm, $tenant, 1, true, true, [[$key]], [], [], [$key]);
            self::assertFalse($grants->holds($tenant, 1, $view));
        }
    }

    public function test_approved_evidence_rechecks_both_users_ceiling_risk_checker_and_time_on_every_observation(): void
    {
        $tenant = TenantId::fromInt(7);
        $now = new DateTimeImmutable('2026-11-30T12:00:00Z');
        $clock = $this->createStub(Clock::class);
        $clock->method('now')->willReturn($now);
        $bound = new ApprovalBinding($tenant, 8, ApprovalAction::TransferRiskPolicy, 'POLICY', 9, hash('sha256', 'sealed intent'));
        $row = new DualApprovalObservation($bound, 'APPROVED', 20, 21, $now, $now, $now->modify('+1 second'));
        $feature = TenantStaffPermission::FeatureEdit->value;
        $risk = TenantStaffPermission::AgentRiskFreeze->value;
        $maker = new TenantStaffPermissions('TENANT', $tenant, 20, true, true, [[$feature]], [], [], [$feature]);
        $checker = new TenantStaffPermissions('TENANT', $tenant, 21, true, true, [[$feature, $risk]], [], [], [$feature, $risk]);
        $facts = [20 => $maker, 21 => $checker];
        $read = static function (TenantId $requestedTenant, int $id) use (&$facts, $tenant): ?TenantStaffPermissions {
            self::assertSame($tenant->value, $requestedTenant->value);
            return $facts[$id] ?? null;
        };
        self::assertTrue($row->matchesForChecker($bound, 'TENANT', 21, $read, $clock));
        foreach ([
            [20, null],
            [21, $maker],
            [20, new TenantStaffPermissions('TENANT', $tenant, 20, false, true, [[$feature]], [], [], [$feature])],
            [20, new TenantStaffPermissions('TENANT', $tenant, 20, true, true, [[$feature]], [], [], [])],
            [21, new TenantStaffPermissions('TENANT', $tenant, 21, true, true, [[$feature]], [], [], [$feature, $risk])],
            [21, new TenantStaffPermissions('TENANT', $tenant, 21, true, false, [[$feature, $risk]], [], [], [$feature, $risk])],
        ] as [$id, $replacement]) {
            $facts = [20 => $maker, 21 => $checker];
            $facts[$id] = $replacement;
            self::assertFalse($row->matchesForChecker($bound, 'TENANT', 21, $read, $clock));
        }
        $facts = [20 => $maker, 21 => $checker];
        foreach ([
            ['PENDING', 20, null, null, '+1 second'],
            ['EXECUTED', 20, 21, $now, '+1 second'],
            ['REJECTED', 20, 21, $now, '+1 second'],
            ['EXPIRED', 20, 21, $now, '+1 second'],
            ['APPROVED', 21, 21, $now, '+1 second'],
            ['APPROVED', 20, 21, null, '+1 second'],
            ['APPROVED', 20, 21, $now, '+0 seconds'],
            ['APPROVED', 20, 21, $now->modify('+1 second'), '+2 seconds'],
        ] as [$status, $initiator, $approver, $decided, $expiry]) {
            $invalid = new DualApprovalObservation($bound, $status, $initiator, $approver, $now, $decided, $now->modify($expiry));
            self::assertFalse($invalid->matchesForChecker($bound, 'TENANT', 21, $read, $clock));
        }
        self::assertFalse($row->matchesForChecker($bound, 'TENANT', 22, $read, $clock));
        self::assertFalse($row->matchesForChecker($bound, 'AGENT', 21, $read, $clock));
    }

    public function test_an_approval_binds_the_approval_subject_action_and_exact_owner_payload_digest(): void
    {
        $tenant = TenantId::fromInt(7);
        $digest = hash('sha256', '{"amount":"1.00","evidence":"version-1"}');
        $original = [$tenant, 8, ApprovalAction::TransferCorrection, 'TRANSFER', 9, $digest];
        $bound = new ApprovalBinding(...$original);
        self::assertTrue($bound->matches(new ApprovalBinding(...$original)));
        foreach ([
            TenantId::fromInt(8), 9, ApprovalAction::StatementCorrection, 'POLICY', 10,
            hash('sha256', '{"amount":"1.00","evidence":"version-2"}'),
        ] as $index => $value) {
            $different = $original;
            $different[$index] = $value;
            self::assertFalse($bound->matches(new ApprovalBinding(...$different)));
        }
    }
}
