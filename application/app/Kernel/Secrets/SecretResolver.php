<?php

declare(strict_types=1);

namespace App\Kernel\Secrets;

/** The only application path from a reference to use-time secret material. No value cache. */
final readonly class SecretResolver
{
    public function __construct(
        private SecretStore $store,
        private SecretAccessAuditor $auditor,
        private SecretNamespacePolicy $policy,
    ) {
    }

    public function resolve(SecretReference $reference, SecretAccessContext $context): SecretValue
    {
        try {
            $this->policy->assertAllows($reference);
        } catch (SecretAccessDeniedException) {
            $this->audit($reference, $context, 'DENIED');
            throw new SecretAccessDeniedException('Secret access is denied.');
        }

        try {
            $value = $this->store->read($reference);
        } catch (\Throwable) {
            // Vendor exceptions may carry credentials in message, context and previous chains.
            // Do not preserve them as previous exceptions or report them to a generic logger.
            $this->audit($reference, $context, 'UNAVAILABLE');
            throw new SecretUnavailableException('Secret is unavailable.');
        }

        // Failure to audit must not release material to the consuming application.
        $this->audit($reference, $context, 'RESOLVED');

        return $value;
    }

    private function audit(SecretReference $reference, SecretAccessContext $context, string $outcome): void
    {
        $metadata = [
            'plane' => $this->policy->plane->value,
            'namespace' => $reference->namespace,
            'reference_sha256' => hash('sha256', (string) $reference),
            'consumer' => $context->consumer,
            'correlation_id' => $context->correlationId,
            'outcome' => $outcome,
        ];
        try {
            $this->auditor->record($metadata);
        } catch (\Throwable) {
            throw new SecretUnavailableException('Secret access audit is unavailable.');
        }
    }
}

