/** Developer fixtures only. These records never represent a server response or an authorized action. */
export const fixtureCopy=Object.freeze({notice:'Contract fixture — no backend request or financial effect'});
export const CONTRACT_FIXTURE_NOTICE = fixtureCopy.notice;
export const STATE_FIXTURES = Object.freeze([
  { id: 'U0.04-FX01', state: 'loading', title: 'Loading current information', detail: 'Actions remain unavailable until current authority is received.' },
  { id: 'U0.04-FX02', state: 'empty', title: 'No matching records', detail: 'Keep the current filters or adjust them to review other records.' },
  { id: 'U0.04-FX03', state: 'error', title: 'Check the highlighted fields', detail: 'The draft stays in memory while you correct the input.' },
  { id: 'U0.04-FX04', state: 'not-found', title: 'The record is unavailable', detail: 'The requested record cannot be displayed.' },
  { id: 'U0.04-FX05', state: 'permission-removed', title: 'This action is unavailable', detail: 'Previously accessible details have been removed.' },
  { id: 'U0.04-FX06', state: 'offline', title: 'Connection unavailable', detail: 'Last received information is shown. Actions are unavailable until it is refreshed.' },
  { id: 'U0.04-FX07', state: 'stale', title: 'Information may have changed', detail: 'Refresh and review the latest information before confirming.' },
  { id: 'U0.04-FX08', state: 'checking-result', title: 'Checking the request result', detail: 'The result is unconfirmed. Keep the original intent when checking or retrying.' },
] as const);
export const UNAVAILABLE_METRIC_FIXTURE = Object.freeze({ value: null, availability: 'unavailable' } as const);

export type StateFixtureId=(typeof STATE_FIXTURES)[number]['id'];
export type StateCopyPack=Partial<Record<StateFixtureId,Readonly<{title?:string;detail?:string}>>>;
/** Copy-only projection. Stable fixture ids/states remain unchanged and the base is never mutated. */
export function stateFixtures(copy:StateCopyPack={}){
 return Object.freeze(STATE_FIXTURES.map(fixture=>Object.freeze({...fixture,
  title:typeof copy[fixture.id]?.title==='string'?copy[fixture.id]!.title!:fixture.title,
  detail:typeof copy[fixture.id]?.detail==='string'?copy[fixture.id]!.detail!:fixture.detail
 })));
}
