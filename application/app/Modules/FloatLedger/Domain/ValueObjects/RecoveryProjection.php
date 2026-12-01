<?php

declare(strict_types=1);

namespace App\Modules\FloatLedger\Domain\ValueObjects;

use DomainException;

/** Full-or-stop arithmetic shared by credit-triggered and explicit evaluations (backend/04 Flow 23). */
final readonly class RecoveryProjection
{
    /** @param list<OutstandingObligation> $recoverable */
    private function __construct(
        public AccountFloatSnapshot $before,
        public AccountFloatSnapshot $after,
        public array $recoverable,
        public ?OutstandingObligation $stoppedAt,
    ) {}

    /**
     * Supply the complete outstanding set for the account. On the credit-triggered path
     * the input balance already includes the independently due credit.
     */
    public static function evaluate(AccountFloatSnapshot $current, OutstandingObligation ...$outstanding): self
    {
        $ids = [];
        $originals = [];
        foreach ($outstanding as $item) {
            if (!$current->account->equals($item->account) || isset($ids[$item->id]) || isset($originals[$item->originalEntryId])) {
                throw new DomainException('Outstanding obligations must be unique and belong to the evaluated account.');
            }
            $ids[$item->id] = true;
            $originals[$item->originalEntryId] = true;
        }
        usort($outstanding, static fn (OutstandingObligation $a, OutstandingObligation $b): int =>
            ($a->createdAt <=> $b->createdAt) ?: ($a->id <=> $b->id));

        $after = $current;
        $recoverable = [];
        foreach ($outstanding as $item) {
            if ($after->balance->available->compareTo($item->amount) < 0) {
                return new self($current, $after, $recoverable, $item);
            }
            $after = $after->projectedBalance($item->amount->negate());
            $recoverable[] = $item;
        }

        return new self($current, $after, $recoverable, null);
    }
}
