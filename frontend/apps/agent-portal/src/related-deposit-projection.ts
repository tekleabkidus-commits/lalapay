import {compareUtcTimestamps, formatMoney, tryFormatTimestamp} from '@lalapay/shared-utils';

interface Scope {
  session: string;
  tenant: string;
  agent: string;
  provider: string;
  revision: string;
}

interface Identity extends Scope {
  fresh: boolean;
  player: string;
  maskedId: string;
  maskedName: string;
  observedAt: string;
}

export interface RelatedCandidate extends Scope {
  player: string;
  source: 'routed';
  reference: string;
  status: 'EXPIRED' | 'PAYMENT_NOT_FOUND';
  closedAt: string;
  requested: string;
  currency: string;
  method: 'bank' | 'wallet';
}

export interface RelatedWindow extends Scope {
  realm: 'agent';
  lifecycle: string;
  featureEnabled: boolean;
  grants: readonly string[];
  limitsEnabled: boolean;
  lookupAvailable: boolean;
  entryPermitted: boolean;
  fresh: boolean;
  observedAt: string;
  requestedPlayer: string;
  lookup: Identity | null;
  linkRequired: boolean;
  rows: readonly RelatedCandidate[];
}

const text = (value: unknown) => typeof value === 'string' && value.trim().length > 0;
const matches = (pattern: RegExp, value: unknown) => typeof value === 'string' && pattern.test(value);
const stamp = (time: string) => tryFormatTimestamp(time, 'UTC');

// The supplied display name may have one or more masked initials in the player's script.
const maskedName = /^\p{L}\p{M}*•+(?: \p{L}\p{M}*•+)*$/u;

function sameWindow(value: Scope, view: Scope) {
  return value.session === view.session && value.tenant === view.tenant
    && value.provider === view.provider && value.revision === view.revision;
}

export function allowsRelated(view: RelatedWindow | null | undefined): view is RelatedWindow {
  if (!view || view.realm !== 'agent' || view.lifecycle !== 'ACTIVE') return false;
  if (![view.session, view.tenant, view.agent, view.provider, view.revision].every(text)) return false;
  return view.featureEnabled === true && view.limitsEnabled === true && view.entryPermitted === true
    && view.lookupAvailable === true && Array.isArray(view.grants) && view.grants.includes('manual_deposits.create');
}

export function suppliedPlayer(view: RelatedWindow) {
  if (!allowsRelated(view) || view.fresh !== true || !Array.isArray(view.rows) || typeof view.linkRequired !== 'boolean') return null;

  const identity = view.lookup;
  if (!identity || identity.fresh !== true || !sameWindow(identity, view) || identity.agent !== view.agent) return null;
  if (!text(view.requestedPlayer) || identity.player !== view.requestedPlayer) return null;
  if (!stamp(identity.observedAt) || !stamp(view.observedAt) || compareUtcTimestamps(identity.observedAt, view.observedAt) > 0) return null;
  if (!matches(/^•••• [0-9]{4}$/, identity.maskedId) || !matches(maskedName, identity.maskedName)) return null;
  return identity;
}

/** Match the bound player ID and agent assignment. The display mask has no authority. */
export function relatedCandidates(view: RelatedWindow, confirmedPlayer: string | null) {
  const player = suppliedPlayer(view);
  if (!player || confirmedPlayer !== player.player) return [];

  const scoped = view.rows.filter(row => row && sameWindow(row, view));
  const seen = new Set<string>();
  const duplicates = new Set<string>();
  for (const row of scoped) {
    if (seen.has(row.reference)) duplicates.add(row.reference);
    seen.add(row.reference);
  }

  return scoped.flatMap(row => {
    if (row.agent !== view.agent || row.player !== player.player || duplicates.has(row.reference)) return [];
    if (row.source !== 'routed' || !['EXPIRED', 'PAYMENT_NOT_FOUND'].includes(row.status)) return [];
    if (!matches(/^DP-LOCAL-[A-Z0-9-]+$/, row.reference) || !stamp(row.closedAt) || compareUtcTimestamps(row.closedAt, view.observedAt) > 0) return [];
    if (row.currency !== 'ETB' || !matches(/^(?:0|[1-9][0-9]{0,15})\.[0-9]{2}$/, row.requested) || row.requested === '0.00') return [];
    if (row.method !== 'bank' && row.method !== 'wallet') return [];

    return [{
      reference: row.reference,
      status: row.status,
      closedAt: row.closedAt,
      requested: formatMoney(row.requested, row.currency),
      method: row.method,
    }];
  });
}
