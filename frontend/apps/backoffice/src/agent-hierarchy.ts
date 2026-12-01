import {compareUtcTimestamps, tryFormatTimestamp} from '@lalapay/shared-utils';
import {canReadAgentAdmin, sameAgentAdminScope, type AgentAdminContext, type AgentAdminScope} from './agent-admin-scope';

export interface HierarchyParty {
  tenant: string;
  agent: string;
  reference: string;
}

export interface RelationshipPeriod {
  scope: AgentAdminScope;
  subject: HierarchyParty;
  parent: HierarchyParty | null;
  // Ordered reporting ancestors, from the root to the direct parent, supplied with this period.
  ancestors: readonly HierarchyParty[];
  effectiveFrom: string;
  effectiveTo: string | null;
  version: number;
}

export interface HierarchyRead {
  scope: AgentAdminScope;
  complete: boolean;
  current: RelationshipPeriod;
  history: readonly RelationshipPeriod[];
}

const localAgentReference = /^AG-LOCAL-[A-Z0-9]+(?:-[A-Z0-9]+)*$/;

function validParty(party: HierarchyParty | undefined, tenant: string): boolean {
  return !!party && party.tenant === tenant && typeof party.agent === 'string' && !!party.agent.trim()
    && typeof party.reference === 'string' && localAgentReference.test(party.reference);
}

function readPeriod(scope: AgentAdminScope, row: RelationshipPeriod) {
  if (!row || !sameAgentAdminScope(scope, row.scope) || !validParty(row.subject, scope.tenant)
    || row.subject.agent !== scope.agent || !Array.isArray(row.ancestors)
    || !Number.isSafeInteger(row.version) || row.version < 1
    || !tryFormatTimestamp(row.effectiveFrom, 'UTC') || compareUtcTimestamps(row.effectiveFrom, scope.asOf) > 0) return null;
  if (row.effectiveTo !== null && (!tryFormatTimestamp(row.effectiveTo, 'UTC')
    || compareUtcTimestamps(row.effectiveFrom, row.effectiveTo) >= 0
    || compareUtcTimestamps(row.effectiveTo, scope.asOf) > 0)) return null;

  const agents = new Set([scope.agent]);
  const references = new Set([row.subject.reference]);
  const path: string[] = [];
  for (const ancestor of row.ancestors) {
    if (!validParty(ancestor, scope.tenant) || agents.has(ancestor.agent) || references.has(ancestor.reference)) return null;
    agents.add(ancestor.agent);
    references.add(ancestor.reference);
    path.push(ancestor.reference);
  }
  const direct = row.ancestors.at(-1);
  if (row.parent === null ? !!direct : !validParty(row.parent, scope.tenant)
    || !direct || direct.agent !== row.parent.agent || direct.reference !== row.parent.reference) return null;

  return {subject: row.subject.reference, parent: row.parent?.reference ?? null, path,
    effectiveFrom: row.effectiveFrom, effectiveTo: row.effectiveTo, version: row.version};
}

/** Accept only the recorded current and historical periods for this one staff observation. */
export function readAgentHierarchy(context: AgentAdminContext, read: HierarchyRead | null | undefined) {
  if (!canReadAgentAdmin(context, 'agents.view') || read?.complete !== true
    || !sameAgentAdminScope(context, read.scope) || !Array.isArray(read.history)) return null;
  const current = readPeriod(context, read.current);
  if (!current || current.effectiveTo !== null) return null;

  const history = [];
  for (const row of read.history) {
    const period = readPeriod(context, row);
    if (!period || period.effectiveTo === null || period.subject !== current.subject) return null;
    history.push({...period, effectiveTo: period.effectiveTo});
  }
  history.sort((left, right) => compareUtcTimestamps(right.effectiveFrom, left.effectiveFrom));
  let nextStart = current.effectiveFrom;
  const versions = new Set([current.version]);
  for (const period of history) {
    if (versions.has(period.version) || compareUtcTimestamps(period.effectiveTo, nextStart) !== 0) return null;
    nextStart = period.effectiveFrom;
    versions.add(period.version);
  }
  return {current, history};
}
