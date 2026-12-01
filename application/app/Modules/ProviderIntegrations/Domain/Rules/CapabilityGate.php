<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\Rules;

use App\Modules\ProviderIntegrations\Domain\ValueObjects\CallbackAckSemantics;
use App\Modules\ProviderIntegrations\Domain\ValueObjects\WithdrawalMode;

/** Offline capability predicates for previously verified facts from one pinned integration/version. */
final class CapabilityGate
{
    /** @param list<string> $declaredCurrencies */
    public static function hasModeAndCurrency(?WithdrawalMode $mode, array $declaredCurrencies, string $tenantCurrency): bool
    {
        return $mode !== null && preg_match('/^[A-Z]{3}$/D', $tenantCurrency) === 1
            && in_array($tenantCurrency, $declaredCurrencies, true);
    }

    /** A received-only 2xx leaves the hold active, even when subsequent finality can be obtained. */
    public static function hasPspDepositFinalityPath(
        ?CallbackAckSemantics $ack,
        bool $verifiedFinalityLookup,
        bool $verifiedLaterFinalityCallback,
    ): bool {
        return match ($ack) {
            CallbackAckSemantics::FinancialFinality => true,
            CallbackAckSemantics::ReceivedOnly => $verifiedFinalityLookup || $verifiedLaterFinalityCallback,
            null => false,
        };
    }

    public static function hasDebitAndRefundCancellationPath(bool $nativeRefundIdempotency, bool $reliableRefundStatusLookup): bool
    {
        return $nativeRefundIdempotency || $reliableRefundStatusLookup;
    }
}
