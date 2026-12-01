<?php

declare(strict_types=1);

namespace App\Modules\ProviderIntegrations\Domain\ValueObjects;

/** A normalized observation after transport validation and content matching by the source owner. */
final readonly class ProviderFinalityEvidence
{
    public function __construct(public FinancialProviderIntent $intent, public ProviderResult $result) {}
}
