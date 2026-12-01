<?php

declare(strict_types=1);

namespace Tests\Fixtures\Provider;

use App\Kernel\Shared\Money\Money;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderAmountEncoding;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\ProviderResult;
use LogicException;

/** In-memory financial-method fixture declaring native idempotency. All scripted results are synthetic. */
final class FakeFinancialProvider
{
    /** @var list<array{intent: FinancialProviderIntent, result: ProviderResult}> */
    private array $executions = [];

    /** A lost response hides the recorded outcome. A later matching call sees that same outcome. */
    public function attempt(FinancialProviderIntent $intent, ProviderResult $scripted, bool $loseResponse = false): ProviderResult
    {
        foreach ($this->executions as $execution) {
            if (!$execution['intent']->sameKeyAs($intent)) {
                continue;
            }
            if (!$execution['intent']->sameIntentAs($intent)) {
                throw new LogicException('Synthetic provider refused conflicting content for the same operation key.');
            }
            return $loseResponse ? ProviderResult::ambiguous() : $execution['result'];
        }

        $this->executions[] = ['intent' => $intent, 'result' => $scripted];
        return $loseResponse ? ProviderResult::ambiguous() : $scripted;
    }

    /** Exercise an in-memory JSON amount exchange at the currency pinned by the fixture. */
    public function roundTripAmount(Money $amount, ProviderAmountEncoding $encoding): Money
    {
        $wire = json_encode($encoding->encode($amount), JSON_THROW_ON_ERROR);
        return $encoding->decode(json_decode($wire, flags: JSON_THROW_ON_ERROR), $amount->currency());
    }

    public function executionCount(): int
    {
        return count($this->executions);
    }
}
