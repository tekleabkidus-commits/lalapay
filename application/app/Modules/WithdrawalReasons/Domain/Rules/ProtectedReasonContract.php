<?php

declare(strict_types=1);

namespace App\Modules\WithdrawalReasons\Domain\Rules;

/** Immutable code semantics in domains/11 §7, R-005 and CHG-0005. */
final class ProtectedReasonContract
{
    public const REQUIRED = [
        'ACCOUNT_NAME_MISMATCH_WITH_DEPOSIT' => ['CANCEL', 'PLAYER_DETAILS'],
        'INVALID_ACCOUNT_NUMBER' => ['CANCEL', 'PLAYER_DETAILS'],
        'ACCOUNT_NOT_FOUND' => ['CANCEL', 'PLAYER_DETAILS'],
        'ROUTING_EXHAUSTED' => ['CANCEL', 'SYSTEM'],
        'AGENT_UNAVAILABLE_SYSTEM' => ['REDIRECT', 'SYSTEM'],
        // R-005 fixes actor, action and impact but leaves the category unspecified.
        'HOLD_HORIZON_SYSTEM' => ['CANCEL', null],
        'PLAYER_CANCELLED_SYSTEM' => ['CANCEL', 'PLAYER_DETAILS'],
        'PROVIDER_HOLD_REVOKED_SYSTEM' => ['CANCEL', 'SYSTEM'],
    ];

    public static function matches(string $code, string $action, mixed $category, mixed $impact): bool
    {
        if (!is_string($category) || trim($category) === '' || !in_array($impact,['NONE','NEGATIVE'],true)) {
            return false;
        }
        $protected = self::REQUIRED[$code] ?? null;
        return $protected === null || ($action === $protected[0] && ($protected[1] === null || $category === $protected[1]) && $impact === 'NONE');
    }

    public static function selectableBy(string $code,string $actor): bool
    {
        return match ($code) {
            'ROUTING_EXHAUSTED','HOLD_HORIZON_SYSTEM','PROVIDER_HOLD_REVOKED_SYSTEM' => $actor === 'SYSTEM',
            'AGENT_UNAVAILABLE_SYSTEM' => in_array($actor,['SYSTEM','STAFF'],true),
            'PLAYER_CANCELLED_SYSTEM' => $actor === 'PLAYER',
            default => in_array($actor,['AGENT','STAFF'],true),
        };
    }
}
