/** Complete named api/09 v1.4.0 catalog, including entries explicitly NOT HTTP errors. */
type Recovery = 'refetch-and-confirm' | 'correct-input' | 'same-intent-after-delay' | 'wait-for-change' | 'approval' | 'sign-in' | 'step-up-same-intent' | 'restart' | 'none';
type CacheEffect = 'invalidate-resource' | 'remove-resource' | 'purge-authority' | 'invalidate-features' | 'none';
type HttpRule = Readonly<{ channel: 'http'; http: number; recovery: Recovery; cacheEffect: CacheEffect; title: string; guidance: string }>;
type NonHttpRule = Readonly<{ channel: 'state' | 'internal' | 'informational' | 'alert' }>;
const http = (status: number, recovery: Recovery, cacheEffect: CacheEffect, title: string, guidance: string): HttpRule =>
  Object.freeze({ channel: 'http', http: status, recovery, cacheEffect, title, guidance });
export const ERROR_CATALOG = Object.freeze({
  INVALID_STATE_TRANSITION: http(409, 'refetch-and-confirm', 'invalidate-resource', 'This action is no longer available', 'Refresh the record and review its current state.'),
  STALE_ASSIGNMENT_VERSION: http(409, 'refetch-and-confirm', 'invalidate-resource', 'The assignment changed', 'Refresh to see the current assignment before confirming again.'),
  REASON_CONFIGURATION_CHANGED: http(409, 'refetch-and-confirm', 'invalidate-resource', 'The available reasons changed', 'Refresh the reasons and confirm the action again.'),
  STALE_RESOURCE_VERSION: http(409, 'refetch-and-confirm', 'invalidate-resource', 'The record changed', 'Refresh and review the latest information before confirming again.'),
  UNPAID_CONFIRMATION_REQUIRED: http(422, 'correct-input', 'none', 'Confirmation is required', 'Review the payment context and explicitly confirm the required statement.'),
  PROCESSING_IN_PROGRESS: http(409, 'same-intent-after-delay', 'none', 'The request is still processing', 'Wait for the retry interval, then check or retry the unchanged intent.'),
  INSUFFICIENT_AVAILABLE_FLOAT: http(422, 'wait-for-change', 'invalidate-resource', 'Available float is insufficient', 'Refresh the current available float before considering a new confirmation.'),
  EXTERNAL_REFERENCE_ALREADY_USED: http(409, 'correct-input', 'invalidate-resource', 'The reference cannot be used', 'Check the reference or contact support.'),
  IDEMPOTENCY_PAYLOAD_MISMATCH: http(422, 'none', 'none', 'The request could not be safely matched', 'Stop this attempt and contact support. Do not retry it automatically.'),
  LIMIT_EXCEEDED: http(422, 'none', 'invalidate-resource', 'A limit was reached', 'Review the current limits and their server-provided reset window.'),
  CAP_EXCEEDED: http(422, 'none', 'invalidate-resource', 'A cap was reached', 'Review the current caps and their server-provided reset window.'),
  RELATED_DEPOSIT_INELIGIBLE: http(422, 'correct-input', 'none', 'The related deposit cannot be used', 'Review the selected deposit and the available options.'),
  DUAL_APPROVAL_REQUIRED: http(403, 'approval', 'invalidate-resource', 'Another approval is required', 'Review the approval status before continuing.'),
  DUAL_APPROVAL_INVALID: http(409, 'none', 'invalidate-resource', 'The approval is no longer valid', 'Refresh the approval details. This attempt cannot continue.'),
  UNAUTHENTICATED: http(401, 'sign-in', 'purge-authority', 'Sign in to continue', 'Your session has ended. Sign in again.'),
  FORBIDDEN: http(403, 'none', 'remove-resource', 'This action is unavailable', 'You do not have access to perform this action.'),
  MFA_REAUTH_REQUIRED: http(403, 'step-up-same-intent', 'none', 'Verify your identity', 'Complete verification to continue the unchanged intent.'),
  SESSION_INVALID: http(401, 'restart', 'purge-authority', 'The session has ended', 'Restart the flow to continue.'),
  TENANT_MISMATCH: http(403, 'restart', 'purge-authority', 'The request is unavailable', 'Restart the flow to continue.'),
  SOD_CONFLICT: Object.freeze({ channel: 'informational' } as const),
  RESOURCE_NOT_FOUND: http(404, 'none', 'remove-resource', 'The record is unavailable', 'The requested record cannot be displayed.'),
  TENANT_NOT_FOUND: http(404, 'none', 'remove-resource', 'The record is unavailable', 'The requested record cannot be displayed.'),
  VALIDATION_FAILED: http(422, 'correct-input', 'none', 'Check the highlighted fields', 'Review the input and try again after correcting it.'),
  FEATURE_DISABLED: http(403, 'none', 'invalidate-features', 'This feature is unavailable', 'Refresh to see the currently available features.'),
  PLAYER_NOT_FOUND: http(422, 'correct-input', 'none', 'Check the Player ID', 'The player lookup could not be completed. Check the entered ID.'),
  NO_AGENT_AVAILABLE: Object.freeze({ channel: 'state' } as const),
  ROUTING_EXHAUSTED: Object.freeze({ channel: 'internal' } as const),
  PROVIDER_UNAVAILABLE: http(503, 'wait-for-change', 'none', 'The service is temporarily unavailable', 'Try again later. Any existing request must be checked before starting another.'),
  PROVIDER_AMBIGUOUS: Object.freeze({ channel: 'internal' } as const),
  RATE_LIMITED: http(429, 'same-intent-after-delay', 'none', 'Please wait before trying again', 'Wait for the retry interval and preserve any pending intent.'),
  SERVICE_UNAVAILABLE: http(503, 'wait-for-change', 'none', 'The service is temporarily unavailable', 'Try again later. Keep any pending request unchanged.'),
  MISSING_TENANT_CONTEXT: http(500, 'none', 'none', 'The request could not be completed', 'Use the support reference if the problem continues.'),
  INTERNAL_ERROR: http(500, 'none', 'none', 'The request could not be completed', 'Use the support reference if the problem continues.'),
  OUTBOX_DEAD: Object.freeze({ channel: 'alert' } as const),
} satisfies Record<string, HttpRule | NonHttpRule>);

export type CatalogCode = keyof typeof ERROR_CATALOG;
export type HttpErrorCode = { [K in CatalogCode]: typeof ERROR_CATALOG[K] extends HttpRule ? K : never }[CatalogCode];
/** Existing default presentation; operational behavior always comes from ERROR_CATALOG. */
export const problemFallbackCopy=Object.freeze({title:'The request could not be completed',guidance:'Check the current request state before trying again. Use the support reference if needed.',fieldError:'Check this field.'});
export type ProblemCopyPack=Readonly<{
 catalog?:Partial<Record<HttpErrorCode|'UNKNOWN',Readonly<{title?:string;guidance?:string}>>>;
 fieldError?:string;
}>;
function copyText(value:unknown,fallback:string):string{return typeof value==='string'?value:fallback;}

export type SafeProblem = Readonly<{
  code: HttpErrorCode | 'UNKNOWN'; title: string; guidance: string;
  recovery: Recovery; cacheEffect: CacheEffect;
  supportCorrelationId?: string;
  /** Only predeclared fields are exposed; backend text and arbitrary field names are discarded. */
  fieldErrors: Readonly<Record<string, string>>;
}>;

function record(value: unknown): Record<string, unknown> | undefined {
  return value !== null && typeof value === 'object' && !Array.isArray(value) ? value as Record<string, unknown> : undefined;
}

/** Select only by the catalog code. HTTP status/message/detail/retryable never choose UI behavior. */
export function mapProblem(problem: unknown, allowedFields: readonly string[] = [], copy:ProblemCopyPack = {}): SafeProblem {
  const input = record(problem);
  const rawCode = input?.code;
  const rule = typeof rawCode === 'string' && Object.hasOwn(ERROR_CATALOG, rawCode) ? ERROR_CATALOG[rawCode as CatalogCode] : undefined;
  const safeRule = rule?.channel === 'http' ? rule : undefined;
  const correlation = input?.correlation_id;
  const supportCorrelationId = typeof correlation === 'string' && /^[A-Za-z0-9_-]{1,128}$/.test(correlation) ? correlation : undefined;
  const fieldErrors: Record<string, string> = {};
  if (rawCode === 'VALIDATION_FAILED') {
    const fields = record(input?.fields);
    for (const field of allowedFields) {
      if (/^[A-Za-z][A-Za-z0-9_.-]{0,63}$/.test(field) && fields && Object.hasOwn(fields, field)) fieldErrors[field] = copyText(copy.fieldError,problemFallbackCopy.fieldError);
    }
  }
  const code=safeRule ? rawCode as HttpErrorCode : 'UNKNOWN';
  const translated=copy.catalog?.[code];
  return Object.freeze({
    code,
    title: copyText(translated?.title,safeRule?.title ?? problemFallbackCopy.title),
    guidance: copyText(translated?.guidance,safeRule?.guidance ?? problemFallbackCopy.guidance),
    recovery: safeRule?.recovery ?? 'none',
    cacheEffect: safeRule?.cacheEffect ?? 'none',
    ...(supportCorrelationId ? { supportCorrelationId } : {}),
    fieldErrors: Object.freeze(fieldErrors),
  });
}
