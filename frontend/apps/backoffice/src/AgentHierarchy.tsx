import {useId} from 'react';
import {Notice, ResponsiveTable} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {sameAgentAdminScope, type AgentAdminContext} from './agent-admin-scope';
import {readAgentHierarchy, type HierarchyRead} from './agent-hierarchy';
import {hierarchyExamples} from './agent-hierarchy-fixtures';

export const agentHierarchyCopy = {
  title: 'Reporting hierarchy', unavailable: 'Hierarchy unavailable',
  subject: 'Agent', current: 'Current direct parent', top: 'Top-level agent', path: 'Ancestor path',
  from: 'Effective from', until: 'Effective until (exclusive)', version: 'Relationship version',
  history: 'Previous reporting relationships', parent: 'Previous direct parent',
  empty: 'No earlier reporting relationships in this observation.',
  note: 'Past transactions keep the parent recorded at assignment. Each agent keeps a separate account.',
} as const;

function Time({at}: {at: string}) {
  return <time dateTime={at}>{at.replace('T', ' ').replace(/(Z|\+00:00)$/, ' UTC')}</time>;
}

export function AgentHierarchy({context, read, copyPack}: {
  context: AgentAdminContext;
  read?: HierarchyRead | null;
  copyPack?: Partial<Record<keyof typeof agentHierarchyCopy, string>>;
}) {
  const heading = useId();
  const t = createTranslator(agentHierarchyCopy, copyPack);
  const evidence = read === undefined
    ? Object.values(hierarchyExamples).find(example => sameAgentAdminScope(context, example.scope))
    : read;
  const hierarchy = readAgentHierarchy(context, evidence);
  return <section aria-labelledby={heading}>
    <h3 id={heading}>{t('title')}</h3>
    {hierarchy ? <>
      <dl className="reason-facts">
        <div><dt>{t('subject')}</dt><dd>{hierarchy.current.subject}</dd></div>
        <div><dt>{t('current')}</dt><dd>{hierarchy.current.parent ?? t('top')}</dd></div>
        {hierarchy.current.path.length > 1 && <div><dt>{t('path')}</dt><dd>{hierarchy.current.path.join(' → ')}</dd></div>}
        <div><dt>{t('from')}</dt><dd><Time at={hierarchy.current.effectiveFrom}/></dd></div>
        <div><dt>{t('version')}</dt><dd>{hierarchy.current.version}</dd></div>
      </dl>
      {hierarchy.history.length ? <ResponsiveTable caption={t('history')}
        columns={[t('parent'), t('from'), t('until'), t('version')]}
        rows={hierarchy.history.map(row => ({key: String(row.version),
          cells: [row.path.length > 1 ? <>{row.parent}<br/>{t('path')} {row.path.join(' → ')}</> : row.parent ?? t('top'),
            <Time at={row.effectiveFrom}/>, <Time at={row.effectiveTo}/>, String(row.version)]}))}/>
        : <p>{t('empty')}</p>}
      <p>{t('note')}</p>
    </> : <Notice title={t('unavailable')}/>}
  </section>;
}
