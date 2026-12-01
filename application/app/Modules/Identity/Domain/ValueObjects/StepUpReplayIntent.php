<?php

declare(strict_types=1);

namespace App\Modules\Identity\Domain\ValueObjects;

use App\Kernel\Clock\Clock;
use InvalidArgumentException;

/** Evidence for replaying one already-validated keyed intent after step-up (backend/08 §5, api/08 §§3–4). */
final readonly class StepUpReplayIntent
{
    public function __construct(
        private SessionBinding $session,
        private string $action,
        private string $idempotencyKey,
        private string $requestHash,
    ) {
        if (trim($action) === '' || $idempotencyKey === '' || strlen($idempotencyKey) > 128 || $requestHash === '') {
            throw new InvalidArgumentException('Incomplete step-up replay intent.');
        }
    }

    /** The operation owner independently builds the retry hash from the current canonical operation and subject. */
    public function matchesFreshRetry(
        self $retry,
        ?StepUpObservation $stepUp,
        ?SessionObservation $currentSession,
        int $windowSeconds,
        Clock $clock,
    ): bool {
        return $this->session->matches($retry->session)
            && $this->action === $retry->action
            && hash_equals($this->idempotencyKey, $retry->idempotencyKey)
            && hash_equals($this->requestHash, $retry->requestHash)
            && $stepUp !== null
            && $stepUp->freshFor($retry->session, $currentSession, $retry->action, $windowSeconds, $clock);
    }
}
