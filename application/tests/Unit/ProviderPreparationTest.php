<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\Rules\CapabilityGate;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackAckSemantics as Ack;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod as Method;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderOutcome;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderResult;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\StatusLookupVisibility as Visibility;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\WithdrawalMode;
use InvalidArgumentException;
use LogicException;
use PHPUnit\Framework\TestCase;
use Tests\Fixtures\Provider\FakeFinancialProvider;

final class ProviderPreparationTest extends TestCase
{
    private function intent(Method $method, int $tenant = 3, int $integration = 7, string $key = 'key', string $ref = 'ref', string $hash = 'digest'): FinancialProviderIntent
    {
        return new FinancialProviderIntent(TenantId::fromInt($tenant), $integration, $method, $ref, $key, $hash);
    }

    public function test_lost_response_then_replay_observes_one_fake_execution_per_method(): void
    {
        $fake = new FakeFinancialProvider();
        foreach (Method::cases() as $method) {
            $success = ProviderResult::success('fixture-'.$method->value);
            $unknown = $fake->attempt($this->intent($method), $success, loseResponse: true);
            self::assertSame(ProviderOutcome::Ambiguous, $unknown->outcome);
            self::assertNull($unknown->providerReference);
            $replay = $fake->attempt($this->intent($method), ProviderResult::definitiveFailure('FIXTURE_DECLINE'));
            self::assertSame($success, $replay);
        }
        self::assertSame(5, $fake->executionCount());
    }

    public function test_identity_binds_unchanged_key_payload_reference_tenant_integration_and_method(): void
    {
        $intent = $this->intent(Method::Credit);
        foreach ([
            $this->intent(Method::Credit, tenant: 2), $this->intent(Method::Credit, integration: 8),
            $this->intent(Method::Hold), $this->intent(Method::Credit, key: 'Key'),
        ] as $other) {
            self::assertFalse($intent->sameKeyAs($other));
            self::assertFalse($intent->sameIntentAs($other));
        }
        $fake = new FakeFinancialProvider();
        $declined = ProviderResult::definitiveFailure('DECLINED');
        self::assertSame($declined, $fake->attempt($intent, $declined));
        foreach ([$this->intent(Method::Credit, hash: 'Digest'), $this->intent(Method::Credit, ref: 'other')] as $other) {
            self::assertTrue($intent->sameKeyAs($other));
            self::assertFalse($intent->sameIntentAs($other));
            try {
                $fake->attempt($other, ProviderResult::success('other'));
                self::fail('A conflicting retry was accepted.');
            } catch (LogicException) {
                self::assertSame(1, $fake->executionCount());
            }
        }
        $this->expectException(InvalidArgumentException::class);
        $this->intent(Method::Credit, key: '');
    }

    public function test_not_found_depends_on_current_certified_visibility_for_that_operation(): void
    {
        foreach ([true, false] as $supported) {
            foreach ([Visibility::CompletedOnly, Visibility::AcceptedAndCompleted, null] as $visibility) {
                $result = ProviderResult::fromNotFound($supported, $visibility);
                $provesFailure = $supported && $visibility === Visibility::AcceptedAndCompleted;
                self::assertSame($provesFailure ? ProviderOutcome::DefinitiveFailure : ProviderOutcome::Ambiguous, $result->outcome);
                self::assertSame($provesFailure ? 'NOT_FOUND' : null, $result->failureCode);
            }
        }
        $this->expectException(InvalidArgumentException::class);
        ProviderResult::success(' ');
    }

    public function test_partial_or_unsafe_declarations_do_not_supply_required_paths(): void
    {
        self::assertFalse(CapabilityGate::hasModeAndCurrency(null, ['ETB'], 'ETB'));
        self::assertFalse(CapabilityGate::hasModeAndCurrency(WithdrawalMode::DebitAndRefund, ['USD'], 'ETB'));
        self::assertTrue(CapabilityGate::hasModeAndCurrency(WithdrawalMode::ReserveConfirmRelease, ['ETB'], 'ETB'));
        foreach ([false, true] as $first) {
            foreach ([false, true] as $second) {
                self::assertSame($first || $second, CapabilityGate::hasDebitAndRefundCancellationPath($first, $second));
                self::assertSame($first || $second, CapabilityGate::hasPspDepositFinalityPath(Ack::ReceivedOnly, $first, $second));
                self::assertFalse(CapabilityGate::hasPspDepositFinalityPath(null, $first, $second));
                self::assertTrue(CapabilityGate::hasPspDepositFinalityPath(Ack::FinancialFinality, $first, $second));
            }
        }
    }
}
