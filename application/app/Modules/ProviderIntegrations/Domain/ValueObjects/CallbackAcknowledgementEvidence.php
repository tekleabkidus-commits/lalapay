<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

/** Evidence available to an offline observer. A fresh inbound request still needs transport validation. */
enum CallbackAcknowledgementEvidence
{
    case NoMatchedReceipt;
    case ReceivedOnly;
    case NeedsAdapterFinalityContract;

    public static function assess(CallbackInboxState $inbox, ?CallbackAckSemantics $semantics): self
    {
        if ($semantics === null || !in_array($inbox, [
            CallbackInboxState::AwaitingProcessing, CallbackInboxState::ProcessingRecorded, CallbackInboxState::Superseded,
        ], true)) {
            return self::NoMatchedReceipt;
        }
        return $semantics === CallbackAckSemantics::ReceivedOnly ? self::ReceivedOnly : self::NeedsAdapterFinalityContract;
    }
}
