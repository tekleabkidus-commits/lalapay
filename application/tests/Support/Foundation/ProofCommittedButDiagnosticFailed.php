<?php

declare(strict_types=1);

namespace Tests\Support\Foundation;

/** Known transaction return; no automatic command retry after an external log-sink failure. */
final class ProofCommittedButDiagnosticFailed extends \RuntimeException
{
    public function __construct(public readonly ProofResult $result)
    {
        parent::__construct('Proof transaction returned; diagnostic delivery failed. Reconcile the stable identifiers before any retry.');
    }
}
