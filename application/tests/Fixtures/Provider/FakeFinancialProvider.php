<?php

declare(strict_types=1);

namespace Tests\Fixtures\Provider;

use App\Modules\ProviderIntegrations\Domain\ValueObjects\FinancialProviderIntent;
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

    public function executionCount(): int
    {
        return count($this->executions);
    }
}
