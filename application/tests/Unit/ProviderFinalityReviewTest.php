<?php

declare(strict_types=1);

namespace Tests\Unit;

use App\Kernel\Tenancy\TenantId;
use App\Modules\ProviderIntegrations\Domain\Rules\ProviderFinalityReview;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialAdapterMethod;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderEvidenceDisposition as D;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderFinalityEvidence;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderResult;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\StatusLookupVisibility;
use InvalidArgumentException;
use PHPUnit\Framework\TestCase;

final class ProviderFinalityReviewTest extends TestCase
{
    private function intent(int $tenant = 1): FinancialProviderIntent
    {
        return new FinancialProviderIntent(TenantId::fromInt($tenant), 3, FinancialAdapterMethod::Refund, 'sample-wd', 'synthetic-key', 'fixture-digest');
    }

    public function test_stronger_evidence_and_conflicts_are_order_and_replay_independent(): void
    {
        $intent = $this->intent();
        $success = new ProviderFinalityEvidence($intent, ProviderResult::success('synthetic-ref'));
        $otherRef = new ProviderFinalityEvidence($intent, ProviderResult::success('synthetic-other'));
        $inconclusive = new ProviderFinalityEvidence($intent, ProviderResult::fromNotFound(true, StatusLookupVisibility::CompletedOnly));
        $failure = new ProviderFinalityEvidence($intent, ProviderResult::definitiveFailure('DECLINED'));
        foreach ([
            [D::Inconclusive, []],
            [D::Inconclusive, [$inconclusive]],
            [D::SuccessEvidence, [$success, $success, $inconclusive]],
            [D::DefinitiveFailureEvidence, [$inconclusive, $failure]],
            [D::ConflictingFinality, [$success, $inconclusive, $failure]],
            [D::InconsistentProviderReference, [$success, $otherRef, $success]],
            [D::ConflictingFinality, [$success, $otherRef, $failure]],
        ] as [$disposition, $signals]) {
            self::assertSame($disposition, ProviderFinalityReview::assess($intent, $signals));
            self::assertSame($disposition, ProviderFinalityReview::assess($intent, array_reverse($signals)));
        }
    }

    public function test_matching_provider_reference_in_another_tenant_is_inadmissible(): void
    {
        $intent = $this->intent();
        $this->expectException(InvalidArgumentException::class);
        ProviderFinalityReview::assess($intent, [
            new ProviderFinalityEvidence($intent, ProviderResult::success('ref')),
            new ProviderFinalityEvidence($this->intent(2), ProviderResult::success('ref')),
        ]);
    }
}
