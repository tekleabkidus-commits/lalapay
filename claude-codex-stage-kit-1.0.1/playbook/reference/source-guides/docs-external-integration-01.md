# Source guide — docs-external/integration/01

Baseline version: **2.1.0**. Classification: **EXTERNAL**.

Unmodified source: [docs-external/integration/01-lalapay-openapi.yaml](../baseline-2.1.0/docs-external/integration/01-lalapay-openapi.yaml). SHA-256: `17329a3a7efa9028aac19aaf8104224e42b11db57130c2dedb9d01f689148de8`.

Primary planning allocation: [E14](../../engineering/E14/README.md). Consuming work packages: [E9.06](../../engineering/E09/E9.06/README.md), [E14.03](../../engineering/E14/E14.03/README.md), [E14.04](../../engineering/E14/E14.04/README.md).

This guide preserves source text for review. Section-level mappings below use reviewed heading/content rules; document-level fallback rows remain explicitly unreviewed. Global authority references are separate from task ownership. Each section/unit remains **SOURCE_REVIEW_REQUIRED** until its owner verifies exact requirement-to-task/test coverage. Historical/audit/explanatory text is not automatically a normative implementation instruction. Code and sample values are source examples, not execution commands.

## Section navigation

- [SRC143-S001: Complete schema or fixture](#src143-s001)

<a id="src143-s001"></a>

## SRC143-S001 — Complete schema or fixture

Original source lines 1–1326. Mapping: document-level fallback. Review queue: E9.06, E14.03, E14.04. Basis: Unreviewed document candidate set; establish precise applicability before acceptance.

```yaml
# ---
# doc_id: docs-external/integration/01
# doc_version: 2.1.0
# status: EXTERNAL
# changed_on: 2026-09-06
# change_ref: CHG-0008
# supersedes: 2.0.0
# ---
# (front-matter as YAML comments so the OpenAPI document stays single-document; implementation/08 §3 applied by the docs-lint comment-prefix rule)
openapi: 3.2.0
info:
  title: Lala Pay Provider API
  version: 2.0.0
  description: "The Lala Pay Provider API lets betting providers and tenant backends create\ncheckout sessions,\
    \ query transaction status, and receive event callbacks.\n\n**Core rules:**\n- All requests over HTTPS.\
    \ All bodies are JSON (UTF-8).\n- Monetary values are **decimal strings** with an explicit currency object\
    \ —\n  never JSON numbers (e.g. `{\"amount\": \"1500.00\", \"currency\": \"ETB\"}`).\n- Every financial\
    \ mutation requires an `Idempotency-Key` header. Replaying the\n  same key + identical payload returns\
    \ the original result; the same key with\n  a different payload is rejected with `IDEMPOTENCY_PAYLOAD_MISMATCH`.\n\
    - Tenant identity derives from your API credential. Tenant identifiers in\n  payloads are ignored.\n- Resources\
    \ you are not entitled to return `404 RESOURCE_NOT_FOUND` —\n  indistinguishable from nonexistent resources,\
    \ by design.\n- Non-2xx responses use the problem envelope (see `Problem` schema). `code`\n  is the stable\
    \ machine contract; `message` text may change.\n- Sandbox and production credentials are distinct and environment-locked.\n\
    - Reconciliation truth is the feed (`GET /v2/transactions`, `GET /v2/statements/{day}`),\n  listed on the\
    \ finality time basis; webhooks are notifications only.\n\nReconciliation v2 uses captured snapshots and\
    \ immutable statement revisions with durable notices. /v1 checkout/status/callback contracts remain. No\
    \ deployment or certification is asserted by this specification.\n"
  contact:
    name: Lala Pay Integrations
    email: integrations@lalapay.example
servers:
- url: https://api.sandbox.lalapay.example
  description: Sandbox (placeholder; supplied on onboarding)
- url: https://api.lalapay.example
  description: Production (placeholder; supplied on onboarding)
security:
- LalaPaySignature: []
paths:
  /v1/checkout-sessions:
    post:
      operationId: createCheckoutSession
      summary: Create a checkout session (deposit or withdrawal)
      description: 'Server-to-server only. The returned `session.token` is shown exactly once;

        embed the returned `embed_url` in your cashier iframe. Amounts, player

        identity, and permitted methods are fixed server-side by this call —

        nothing in the browser can alter them.

        '
      parameters:
      - $ref: '#/components/parameters/IdempotencyKey'
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/CreateCheckoutSessionRequest'
      responses:
        '201':
          description: Session created.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CheckoutSessionCreated'
        '409':
          description: 'Duplicate `provider_intent_reference` with a different payload, or idempotency payload
            mismatch. An identical replay returns the existing session with `201`.

            '
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/Problem'
        '422':
          $ref: '#/components/responses/ValidationFailed'
        '429':
          $ref: '#/components/responses/RateLimited'
        '503':
          $ref: '#/components/responses/ProviderUnavailable'
  /v1/checkout-sessions/{token_ref}:
    get:
      operationId: getCheckoutSession
      summary: Get session state and bound transaction status
      description: 'Entitlement: the creating credential only. Returns the session state and, once a transaction
        is bound, its player-safe status projection.

        '
      parameters:
      - $ref: '#/components/parameters/TokenRef'
      responses:
        '200':
          description: Session state.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CheckoutSessionState'
        '404':
          $ref: '#/components/responses/NotFound'
  /v1/checkout-sessions/{token_ref}/revoke:
    post:
      operationId: revokeCheckoutSession
      summary: Revoke a session
      description: 'Idempotent. Prevents further use of the session. A transaction already bound to the session
        is unaffected and completes through its own lifecycle.

        '
      parameters:
      - $ref: '#/components/parameters/TokenRef'
      responses:
        '200':
          description: Session revoked (or already terminal).
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/CheckoutSessionState'
        '404':
          $ref: '#/components/responses/NotFound'
  /v1/transactions/{public_ref}:
    get:
      operationId: getTransaction
      summary: Get transaction status (player-safe projection)
      description: 'Returns transactions created via this credential''s sessions only. Statuses are the public
        projection: internal review/recovery states are reported as `PROCESSING`.

        '
      parameters:
      - name: public_ref
        in: path
        required: true
        schema:
          type: string
          example: DP-8F2K1Q
      responses:
        '200':
          description: Transaction status.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TransactionStatus'
        '404':
          $ref: '#/components/responses/NotFound'
  /v1/callbacks/{integration}:
    post:
      operationId: receiveCallback
      summary: Send Lala Pay a provider/PSP event callback
      description: 'Inbound event ingress for integrations whose model pushes events to us.

        Signature over the raw body is mandatory; timestamp must be within the

        replay window (default ±300s). Events are deduplicated on your

        `provider_event_ref`: replays are acknowledged without reprocessing.

        The acknowledgement semantics (financial finality vs delivery receipt)

        are fixed per integration during certification.

        '
      parameters:
      - name: integration
        in: path
        required: true
        schema:
          type: string
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/InboundCallback'
      responses:
        '200':
          description: Acknowledged per the integration's declared ack semantics.
        '400':
          description: Malformed body or timestamp outside replay window.
        '401':
          description: Signature verification failed.
  /v1/health:
    get:
      operationId: getIntegrationHealth
      summary: Credential-scoped integration health snapshot
      responses:
        '200':
          description: Coarse health snapshot (circuit state, callback lag class).
          content:
            application/json:
              schema:
                type: object
                properties:
                  integration_status:
                    type: string
                    enum:
                    - OK
                    - DEGRADED
                    - PAUSED
                  callback_lag_class:
                    type: string
                    enum:
                    - NORMAL
                    - ELEVATED
                    - HIGH
  /v2/transactions:
    get:
      operationId: listFinalizedTransactionsV2
      summary: Captured reconciliation feed on finality basis
      description: Finalized rows in [from,to), scoped to credential lineage. First page captures full canonical
        content; every page binds snapshot_id. to is capped at a durably proven horizon, never now-minus-grace.
        Snapshot TTL 24 hours; expiration returns VALIDATION_FAILED and requires a fresh traversal. Later finality
        evidence can change a new snapshot, never an existing one. Poll statement-notices for changes on old
        finalized days. Complete capture limits apply to the whole normalized query, independently of page
        size. A known oversized query returns VALIDATION_FAILED with safe range-narrowing guidance; transient
        capture contention or deadline failure returns SERVICE_UNAVAILABLE with Retry-After. Results are never
        silently truncated. A tenant horizon alone does not prove coverage for another lineage or older query.
      parameters:
      - name: finalized_from
        in: query
        required: true
        schema:
          type: string
          format: date-time
        description: Inclusive UTC, maximum requested span 31 days.
      - name: finalized_to
        in: query
        required: false
        schema:
          type: string
          format: date-time
        description: Exclusive UTC; defaults/caps to durable checkpoint horizon.
      - name: direction
        in: query
        required: false
        schema:
          type: string
          enum:
          - DEPOSIT
          - WITHDRAWAL
        description: ''
      - &id001
        name: cursor
        in: query
        required: false
        schema:
          type: string
        description: Opaque cursor bound to lineage, query, snapshot and position; never modify.
      - &id002
        name: limit
        in: query
        required: false
        schema:
          type: integer
          minimum: 1
          maximum: 200
          default: 100
        description: ''
      responses:
        '200':
          description: Scoped response.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/FinalizedTransactionPage'
        '403':
          $ref: '#/components/responses/FeatureDisabled'
        '422':
          $ref: '#/components/responses/ValidationFailed'
        '429':
          $ref: '#/components/responses/RateLimited'
        '503':
          $ref: '#/components/responses/ServiceUnavailable'
  /v2/statements/{day}:
    get:
      operationId: getDailyStatementV2
      summary: Versioned daily statement for a historical tenant-local window
      description: OPEN before day end; CLOSING until completeness proven; FINAL only after captured full content
        is verified and published. closed equals state==FINAL. An existing revision never changes. A correction
        publishes a replacement and notice; query revision to pin history. Every page binds the same revision.
        SHA-256 covers RFC8785 canonical object {schema_version,day,timezone,window,currency,revision,supersedes_revision,row_count,totals,rows}
        over all concatenated rows in served order; exclude pagination/metadata/digest. Provider reversal case
        status is excluded. Empty proven days are FINAL with zero totals and a valid digest; unavailable previews
        have null totals. Daily capture covers the complete historical lineage/day including eligible source
        corrections. Oversize or failed capture leaves CLOSING; during correction the prior FINAL revision
        remains retrievable. A day is never silently truncated or split into independently final fragments.
      parameters:
      - name: day
        in: path
        required: true
        schema:
          type: string
          format: date
      - name: revision
        in: query
        required: false
        schema:
          type: integer
          minimum: 1
        description: Omit for latest published; explicit revision pins its immutable content.
      - *id001
      - *id002
      responses:
        '200':
          description: Scoped response.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/DailyStatement'
              examples:
                five-withdrawals-final-v2:
                  summary: five-withdrawals-final-v2.json
                  value:
                    schema_version: 2
                    canonicalization: RFC8785
                    day: '2026-09-04'
                    timezone: Africa/Addis_Ababa
                    window:
                      from: '2026-09-03T21:00:00.000000Z'
                      to: '2026-09-04T21:00:00.000000Z'
                    currency: ETB
                    state: FINAL
                    closed: true
                    revision: 1
                    supersedes_revision: null
                    row_count: 5
                    totals:
                      deposits:
                        count: 0
                        requested_amount: '0.00'
                        confirmed_count: 0
                        confirmed_amount: '0.00'
                        not_confirmed_count: 0
                      withdrawals:
                        count: 5
                        requested_amount: '10000.00'
                        confirmed_count: 4
                        confirmed_amount: '8000.00'
                        confirmed_provider_finalized_count: 4
                        confirmed_provider_finalized_amount: '8000.00'
                        confirmed_provider_unfinalized_count: 0
                        confirmed_provider_unfinalized_amount: '0.00'
                        cancelled_count: 1
                        cancelled_amount: '2000.00'
                        failed_count: 0
                        failed_amount: '0.00'
                    rows:
                    - public_ref: WD-FIX-001
                      direction: WITHDRAWAL
                      status: CONFIRMED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:00:00.000000Z'
                      updated_at: '2026-09-04T10:01:00.000000Z'
                      finalized_at: '2026-09-04T10:01:00.000000Z'
                      resource_version: 4
                      provider_finality: FINALIZED
                    - public_ref: WD-FIX-002
                      direction: WITHDRAWAL
                      status: CONFIRMED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:00:00.000000Z'
                      updated_at: '2026-09-04T10:02:00.000000Z'
                      finalized_at: '2026-09-04T10:02:00.000000Z'
                      resource_version: 4
                      provider_finality: FINALIZED
                    - public_ref: WD-FIX-003
                      direction: WITHDRAWAL
                      status: CONFIRMED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:00:00.000000Z'
                      updated_at: '2026-09-04T10:03:00.000000Z'
                      finalized_at: '2026-09-04T10:03:00.000000Z'
                      resource_version: 4
                      provider_finality: FINALIZED
                    - public_ref: WD-FIX-004
                      direction: WITHDRAWAL
                      status: CONFIRMED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:00:00.000000Z'
                      updated_at: '2026-09-04T10:04:00.000000Z'
                      finalized_at: '2026-09-04T10:04:00.000000Z'
                      resource_version: 4
                      provider_finality: FINALIZED
                    - public_ref: WD-FIX-005
                      direction: WITHDRAWAL
                      status: CANCELLED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:00:00.000000Z'
                      updated_at: '2026-09-04T10:05:00.000000Z'
                      finalized_at: '2026-09-04T10:05:00.000000Z'
                      resource_version: 4
                      provider_finality: NONE
                      cancel_origin: PLAYER
                    generated_at: '2026-09-04T21:00:10.000000Z'
                    preview_available: true
                    correction_notice: null
                    meta:
                      next_cursor: null
                      has_more: false
                      snapshot_id: 11111111-1111-4111-8111-111111111111
                    digest: sha256:1e0911a32b32de4f64efbb7b6b1346e7ae76e0eb9e44752637cc05ee3b09d52f
                zero-activity-final-v2:
                  summary: zero-activity-final-v2.json
                  value:
                    schema_version: 2
                    canonicalization: RFC8785
                    day: '2026-09-04'
                    timezone: Africa/Addis_Ababa
                    window:
                      from: '2026-09-03T21:00:00.000000Z'
                      to: '2026-09-04T21:00:00.000000Z'
                    currency: ETB
                    state: FINAL
                    closed: true
                    revision: 1
                    supersedes_revision: null
                    row_count: 0
                    totals:
                      deposits:
                        count: 0
                        requested_amount: '0.00'
                        confirmed_count: 0
                        confirmed_amount: '0.00'
                        not_confirmed_count: 0
                      withdrawals:
                        count: 0
                        requested_amount: '0.00'
                        confirmed_count: 0
                        confirmed_amount: '0.00'
                        confirmed_provider_finalized_count: 0
                        confirmed_provider_finalized_amount: '0.00'
                        confirmed_provider_unfinalized_count: 0
                        confirmed_provider_unfinalized_amount: '0.00'
                        cancelled_count: 0
                        cancelled_amount: '0.00'
                        failed_count: 0
                        failed_amount: '0.00'
                    rows: []
                    generated_at: '2026-09-04T21:00:10.000000Z'
                    preview_available: true
                    correction_notice: null
                    meta:
                      next_cursor: null
                      has_more: false
                      snapshot_id: 11111111-1111-4111-8111-111111111111
                    digest: sha256:b363d4f500abc89dabca70176aa088d763d3c135a6e033877e87897a00102072
                customization-exception-final-v2:
                  summary: customization-exception-final-v2.json
                  value:
                    schema_version: 2
                    canonicalization: RFC8785
                    day: '2026-09-04'
                    timezone: Africa/Addis_Ababa
                    window:
                      from: '2026-09-03T21:00:00.000000Z'
                      to: '2026-09-04T21:00:00.000000Z'
                    currency: ETB
                    state: FINAL
                    closed: true
                    revision: 1
                    supersedes_revision: null
                    row_count: 2
                    totals:
                      deposits:
                        count: 1
                        requested_amount: '2000.00'
                        confirmed_count: 1
                        confirmed_amount: '2500.00'
                        not_confirmed_count: 0
                      withdrawals:
                        count: 1
                        requested_amount: '2000.00'
                        confirmed_count: 1
                        confirmed_amount: '2000.00'
                        confirmed_provider_finalized_count: 0
                        confirmed_provider_finalized_amount: '0.00'
                        confirmed_provider_unfinalized_count: 1
                        confirmed_provider_unfinalized_amount: '2000.00'
                        cancelled_count: 0
                        cancelled_amount: '0.00'
                        failed_count: 0
                        failed_amount: '0.00'
                    rows:
                    - public_ref: WD-FIX-001
                      direction: WITHDRAWAL
                      status: CONFIRMED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:00:00.000000Z'
                      updated_at: '2026-09-04T10:01:00.000000Z'
                      finalized_at: '2026-09-04T10:01:00.000000Z'
                      resource_version: 4
                      provider_finality: NONE
                    - public_ref: DP-FIX-001
                      direction: DEPOSIT
                      status: CONFIRMED
                      requested_amount:
                        amount: '2000.00'
                        currency: ETB
                      confirmed_amount:
                        amount: '2500.00'
                        currency: ETB
                      method: CBE
                      created_at: '2026-09-03T20:58:00.000000Z'
                      updated_at: '2026-09-04T10:06:00.000000Z'
                      finalized_at: '2026-09-04T10:06:00.000000Z'
                      resource_version: 5
                    generated_at: '2026-09-04T21:00:10.000000Z'
                    preview_available: true
                    correction_notice: null
                    meta:
                      next_cursor: null
                      has_more: false
                      snapshot_id: 11111111-1111-4111-8111-111111111111
                    digest: sha256:53fd9c2b4873a78842a1f4537eb2898a39136203bea67448d5522d78eba0d3c0
        '404':
          $ref: '#/components/responses/NotFound'
        '403':
          $ref: '#/components/responses/FeatureDisabled'
        '422':
          $ref: '#/components/responses/ValidationFailed'
        '429':
          $ref: '#/components/responses/RateLimited'
        '503':
          $ref: '#/components/responses/ServiceUnavailable'
  /v2/statement-notices:
    get:
      operationId: listStatementNoticesV2
      summary: Durable replacement-statement notices
      description: Append-only notices in committed per-lineage publication order. Cursor is exclusive-after
        and always returned as polling position even when has_more=false. Without cursor enumerate retained
        notices. Deduplicate notice_id; fetch exact revision; verify whole digest then atomically replace the
        prior day contribution, never append both or post a wallet credit. An expired cursor requires rescan/dedup.
        Same feature/auth as v2 statements.
      parameters:
      - *id001
      - *id002
      responses:
        '200':
          description: Scoped response.
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/StatementNoticePage'
        '403':
          $ref: '#/components/responses/FeatureDisabled'
        '422':
          $ref: '#/components/responses/ValidationFailed'
        '429':
          $ref: '#/components/responses/RateLimited'
        '503':
          $ref: '#/components/responses/ServiceUnavailable'
  /v1/transactions:
    get:
      operationId: legacyReconciliationFeed
      deprecated: true
      summary: Legacy reconciliation — not enabled for production launch
      description: The prior closure guarantee is unsafe. This legacy surface stays unavailable pending a separately
        certified compatibility and migration plan. Use v2 after recertification. Existing v1 transaction-by-reference
        remains available. Published migration/notice obligations still apply; this document does not authorize
        an unannounced live shutdown.
      parameters: []
      responses:
        '503':
          $ref: '#/components/responses/ServiceUnavailable'
  /v1/statements/{day}:
    get:
      operationId: legacyDailyStatement
      deprecated: true
      summary: Legacy reconciliation — not enabled for production launch
      description: The prior closure guarantee is unsafe. This legacy surface stays unavailable pending a separately
        certified compatibility and migration plan. Use v2 after recertification. Existing v1 transaction-by-reference
        remains available. Published migration/notice obligations still apply; this document does not authorize
        an unannounced live shutdown.
      parameters:
      - name: day
        in: path
        required: true
        schema:
          type: string
          format: date
      responses:
        '503':
          $ref: '#/components/responses/ServiceUnavailable'
components:
  securitySchemes:
    LalaPaySignature:
      type: apiKey
      in: header
      name: X-LalaPay-Signature
      description: 'HMAC-SHA256 request signature: `HMAC(secret, method + "\n" + path + "\n"

        + X-LalaPay-Timestamp + "\n" + SHA256(body))`, hex-encoded. Send the key

        ID in `X-LalaPay-Key-Id` and the Unix timestamp in `X-LalaPay-Timestamp`

        (±300s window). Full walkthrough: Integration Guide §3.

        '
  parameters:
    IdempotencyKey:
      name: Idempotency-Key
      in: header
      required: true
      schema:
        type: string
        maxLength: 128
      description: Unique per logical operation. Reuse only for retries of the identical request.
    TokenRef:
      name: token_ref
      in: path
      required: true
      schema:
        type: string
      description: The opaque session reference returned at creation.
  responses:
    NotFound:
      description: Resource does not exist or is not visible to this credential.
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Problem'
    ValidationFailed:
      description: Request failed validation. `fields` maps field paths to messages.
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Problem'
    RateLimited:
      description: Rate ceiling exceeded. Honor `Retry-After`.
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Problem'
    ProviderUnavailable:
      description: New sessions temporarily refused (integration degraded or paused).
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Problem'
    FeatureDisabled:
      description: The feature is not enabled for your tenant (`FEATURE_DISABLED`).
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Problem'
    ServiceUnavailable:
      description: SERVICE_UNAVAILABLE; a proven reconciliation snapshot is not currently available. Retry
        with backoff; never interpret as an empty final day.
      headers:
        Retry-After:
          schema:
            type: integer
            minimum: 1
      content:
        application/json:
          schema:
            $ref: '#/components/schemas/Problem'
  schemas:
    Money:
      type: object
      required:
      - amount
      - currency
      properties:
        amount:
          type: string
          pattern: ^\d{1,16}(\.\d{1,4})?$
          example: '1500.00'
          description: 'Decimal string with exactly the currency''s minor-unit digits (ETB: 2 — "1500.00";
            a 0-decimal currency: "1500"). "1500.5" or "1500" for ETB is rejected with VALIDATION_FAILED (fields.amount
            = SCALE). Never a JSON number.

            '
        currency:
          type: string
          minLength: 3
          maxLength: 3
          example: ETB
    AmountPolicy:
      type: object
      required:
      - type
      properties:
        type:
          type: string
          enum:
          - FIXED
          - RANGE
        amount:
          $ref: '#/components/schemas/Money'
        min:
          $ref: '#/components/schemas/Money'
        max:
          $ref: '#/components/schemas/Money'
    CreateCheckoutSessionRequest:
      type: object
      required:
      - direction
      - player
      - amount_policy
      properties:
        direction:
          type: string
          enum:
          - DEPOSIT
          - WITHDRAWAL
        player:
          type: object
          required:
          - provider_player_id
          properties:
            provider_player_id:
              type: string
              example: P-88231
        amount_policy:
          $ref: '#/components/schemas/AmountPolicy'
        methods:
          type: array
          items:
            type: string
            example: TELEBIRR
          description: Subset of your tenant-enabled method codes; omit for all enabled.
        locale:
          type: string
          example: am
        provider_intent_reference:
          type: string
          description: Your unique intent reference. Permanently deduplicated — survives credential rotation.
        return_context:
          type: object
          description: Opaque data echoed in webhooks/events for your correlation.
    CheckoutSessionCreated:
      type: object
      properties:
        session:
          type: object
          properties:
            token:
              type: string
              description: Shown once. Store securely; not retrievable again.
            token_ref:
              type: string
            embed_url:
              type: string
              format: uri
            expires_at:
              type: string
              format: date-time
            direction:
              type: string
              enum:
              - DEPOSIT
              - WITHDRAWAL
            amount_policy:
              $ref: '#/components/schemas/AmountPolicy'
            methods:
              type: array
              items:
                type: string
    CheckoutSessionState:
      type: object
      properties:
        token_ref:
          type: string
        status:
          type: string
          enum:
          - ACTIVE
          - CONSUMED
          - EXPIRED
          - REVOKED
        expires_at:
          type: string
          format: date-time
        transaction:
          $ref: '#/components/schemas/TransactionStatus'
    TransactionStatus:
      type: object
      properties:
        public_ref: &id003
          type: string
          example: DP-8F2K1Q
        direction: &id004
          type: string
          enum:
          - DEPOSIT
          - WITHDRAWAL
        status:
          type: string
          description: 'Public projection. Deposits: CREATED, AWAITING_PAYMENT, PAYMENT_SUBMITTED, PROCESSING,
            CONFIRMED, PAYMENT_NOT_FOUND, EXPIRED, FAILED. Withdrawals: CREATED, PROCESSING, CONFIRMED, CANCELLED,
            FAILED. Internal review/recovery states surface as PROCESSING.

            '
        requested_amount: &id005
          $ref: '#/components/schemas/Money'
        confirmed_amount: &id006
          allOf:
          - $ref: '#/components/schemas/Money'
          description: Present on confirmed deposits; may differ from requested (customized deposit).
        method: &id007
          type: string
        created_at: &id008
          type: string
          format: date-time
        updated_at: &id009
          type: string
          format: date-time
        return_context: &id010
          type: object
        cancel_origin: &id011
          type: string
          enum:
          - PLAYER
          - AGENT
          - STAFF
          - SYSTEM
          description: Cancelled withdrawals only — who initiated the cancellation. PLAYER = the player cancelled
            from the checkout before any payout began.
        cancellable:
          type: boolean
          description: Withdrawals only — whether a player-initiated cancel is currently possible (surfaced
            in the checkout UI; informational here).
    FinalizedTransaction:
      type: object
      additionalProperties: false
      required:
      - public_ref
      - direction
      - status
      - requested_amount
      - method
      - created_at
      - updated_at
      - finalized_at
      - resource_version
      properties:
        public_ref: *id003
        direction: *id004
        status:
          type: string
          enum:
          - CONFIRMED
          - PAYMENT_NOT_FOUND
          - EXPIRED
          - FAILED
          - CANCELLED
        requested_amount: *id005
        confirmed_amount: *id006
        method: *id007
        created_at: *id008
        updated_at: *id009
        return_context: *id010
        cancel_origin: *id011
        finalized_at:
          type: string
          format: date-time
          description: Recorded terminal event time; distinct from commit visibility and creation day.
        resource_version:
          type: integer
          minimum: 1
        provider_intent_reference: &id013
          type: string
        provider_finality:
          type: string
          enum:
          - NONE
          - FINALIZED
          description: Required on withdrawals; canonical value frozen per snapshot/revision.
      allOf:
      - if:
          properties:
            direction:
              const: WITHDRAWAL
        then:
          required:
          - provider_finality
          properties:
            status:
              enum:
              - CONFIRMED
              - CANCELLED
              - FAILED
          not:
            required:
            - confirmed_amount
        else:
          properties:
            status:
              enum:
              - CONFIRMED
              - PAYMENT_NOT_FOUND
              - EXPIRED
              - FAILED
          not:
            required:
            - provider_finality
      - if:
          properties:
            direction:
              const: DEPOSIT
            status:
              const: CONFIRMED
        then:
          required:
          - confirmed_amount
      - if:
          properties:
            status:
              const: CANCELLED
        then:
          required:
          - cancel_origin
        else:
          not:
            required:
            - cancel_origin
      description: Exact canonical projection; no provider_reversal_status, cancellable, internal states or
        staff/PII data. Source rows may later change; captured projected content does not.
    FinalizedTransactionPage:
      type: object
      required:
      - data
      - meta
      properties:
        data:
          type: array
          items:
            $ref: '#/components/schemas/FinalizedTransaction'
        meta:
          type: object
          required:
          - snapshot_id
          - horizon
          - expires_at
          - next_cursor
          - has_more
          properties:
            snapshot_id:
              type: string
              format: uuid
            horizon: &id012
              type: string
              format: date-time
            expires_at: *id012
            next_cursor: &id014
              type:
              - string
              - 'null'
            has_more:
              type: boolean
    DailyStatement:
      type: object
      required:
      - schema_version
      - canonicalization
      - day
      - timezone
      - window
      - currency
      - state
      - closed
      - revision
      - supersedes_revision
      - row_count
      - totals
      - rows
      - digest
      - generated_at
      - preview_available
      - correction_notice
      - meta
      properties:
        schema_version:
          type: integer
          const: 2
        canonicalization:
          type: string
          const: RFC8785
        day:
          type: string
          format: date
        timezone: *id013
        window:
          type: object
          required:
          - from
          - to
          properties:
            from: *id012
            to: *id012
        currency:
          type: string
          minLength: 3
          maxLength: 3
        state:
          type: string
          enum:
          - OPEN
          - CLOSING
          - FINAL
        closed:
          type: boolean
        revision:
          type:
          - integer
          - 'null'
          minimum: 1
        supersedes_revision:
          type:
          - integer
          - 'null'
          minimum: 1
        row_count:
          type:
          - integer
          - 'null'
          minimum: 0
        totals:
          anyOf:
          - $ref: '#/components/schemas/StatementTotals'
          - type: 'null'
        rows:
          type: array
          items:
            $ref: '#/components/schemas/FinalizedTransaction'
        digest:
          type:
          - string
          - 'null'
          pattern: ^sha256:[0-9a-f]{64}$
        generated_at: *id012
        preview_available:
          type: boolean
        correction_notice:
          anyOf:
          - $ref: '#/components/schemas/StatementNotice'
          - type: 'null'
        meta:
          type: object
          required:
          - next_cursor
          - has_more
          - snapshot_id
          properties:
            next_cursor: *id014
            has_more:
              type: boolean
            snapshot_id:
              type:
              - string
              - 'null'
              format: uuid
            expires_at: *id012
            correction_pending:
              type: boolean
            status_reason: *id013
      allOf:
      - if:
          properties:
            state:
              const: FINAL
        then:
          properties:
            closed:
              const: true
            revision:
              type: integer
              minimum: 1
            row_count: &id015
              type: integer
              minimum: 0
            totals:
              $ref: '#/components/schemas/StatementTotals'
            digest:
              type: string
            preview_available:
              const: true
        else:
          properties:
            closed:
              const: false
            revision:
              type: 'null'
            supersedes_revision:
              type: 'null'
      - if:
          properties:
            preview_available:
              const: false
        then:
          properties:
            row_count:
              type: 'null'
            totals:
              type: 'null'
            digest:
              type: 'null'
            rows:
              maxItems: 0
    InboundCallback:
      type: object
      required:
      - provider_event_ref
      - event_type
      properties:
        provider_event_ref:
          type: string
          description: Your unique event id (dedup key).
        event_type:
          type: string
          description: 'Your event class. Examples: player_credit.completed, withdrawal_hold.completed, player_credit.reversed,
            withdrawal_hold.revoked (the last two only if your capability declaration says you emit them —
            see the Capability Questionnaire Part 5).

            '
        occurred_at:
          type: string
          format: date-time
        data:
          type: object
          description: Must carry our reference (or your mapped reference)
          amount: null
          currency: null
          and your reason code; content is validated against the original operation.: null
    WebhookEnvelope:
      type: object
      description: 'Outbound webhook body Lala Pay POSTs to your endpoint. Signed with `X-Signature: HMAC-SHA256(secret,
        timestamp + "." + raw_body)` and `X-Timestamp`. Delivery is at-least-once and unordered — deduplicate
        on `event_id` and discard stale updates using `resource_version`.

        '
      properties:
        event_id:
          type: string
          format: uuid
        event_type:
          type: string
          enum:
          - deposit.awaiting_payment
          - deposit.payment_submitted
          - deposit.confirmed
          - deposit.payment_not_found
          - deposit.expired
          - withdrawal.processing
          - withdrawal.confirmed
          - withdrawal.cancelled
          - withdrawal.exception_resolved
          - deposit.provider_reversal_reported
        occurred_at:
          type: string
          format: date-time
        resource_type:
          type: string
          enum:
          - DEPOSIT
          - WITHDRAWAL
        resource_ref:
          type: string
        resource_version:
          type: integer
        provider_finality:
          type: string
          enum:
          - NONE
          - FINALIZED
          description: 'Withdrawal events only. FINALIZED = your wallet hold was finalized. NONE = it was not
            (e.g. an exception resolution on a lapsed hold) — reconcile accordingly even when status reads
            CONFIRMED.

            '
        payload:
          $ref: '#/components/schemas/TransactionStatus'
    Problem:
      type: object
      required:
      - code
      - message
      - correlation_id
      - retryable
      properties:
        code:
          type: string
          example: VALIDATION_FAILED
        message:
          type: string
        detail:
          type:
          - string
          - 'null'
        correlation_id:
          type: string
        retryable:
          type: boolean
        resource_version:
          type: integer
          description: Present when refreshing resolves the conflict.
        fields:
          type: object
          additionalProperties:
            type: string
          description: Field-level messages on validation errors.
    StatementTotals:
      type: object
      additionalProperties: false
      required:
      - deposits
      - withdrawals
      properties:
        deposits:
          type: object
          additionalProperties: false
          required:
          - count
          - requested_amount
          - confirmed_count
          - confirmed_amount
          - not_confirmed_count
          properties:
            count: *id015
            requested_amount: &id016
              type: string
              pattern: ^\d+(\.\d{1,4})?$
              description: 'Exact currency-scale decimal string (ETB: 2 digits); currency-specific scale enforced
                by serializer/contract tests.'
            confirmed_count: *id015
            confirmed_amount: *id016
            not_confirmed_count: *id015
        withdrawals:
          type: object
          additionalProperties: false
          required:
          - count
          - requested_amount
          - confirmed_count
          - confirmed_amount
          - confirmed_provider_finalized_count
          - confirmed_provider_finalized_amount
          - confirmed_provider_unfinalized_count
          - confirmed_provider_unfinalized_amount
          - cancelled_count
          - cancelled_amount
          - failed_count
          - failed_amount
          properties:
            count: *id015
            requested_amount: *id016
            confirmed_count: *id015
            confirmed_amount: *id016
            confirmed_provider_finalized_count: *id015
            confirmed_provider_finalized_amount: *id016
            confirmed_provider_unfinalized_count: *id015
            confirmed_provider_unfinalized_amount: *id016
            cancelled_count: *id015
            cancelled_amount: *id016
            failed_count: *id015
            failed_amount: *id016
      description: Finality-cohort totals, not creation-day totals. Withdrawal confirmed = provider-finalized
        + provider-unfinalized subsets. Counts and amounts reconcile to rows. Requested amount includes terminal
        cancelled/failed rows; deposits confirmed amounts use C.
    StatementNotice:
      type: object
      additionalProperties: false
      required:
      - notice_id
      - day
      - revision
      - supersedes_revision
      - digest
      - published_at
      - reason
      properties:
        notice_id:
          type: string
          format: uuid
        day:
          type: string
          format: date
        revision:
          type: integer
          minimum: 2
        supersedes_revision:
          type: integer
          minimum: 1
        digest:
          type: string
          pattern: ^sha256:[0-9a-f]{64}$
        published_at: *id012
        reason: *id013
    StatementNoticePage:
      type: object
      required:
      - data
      - meta
      properties:
        data:
          type: array
          items:
            $ref: '#/components/schemas/StatementNotice'
        meta:
          type: object
          required:
          - next_cursor
          - has_more
          properties:
            next_cursor:
              type: string
              description: Always the last scanned polling position, even for an empty page.
            has_more:
              type: boolean
```
