import {useId} from 'react';
import {createTranslator, formatTimestamp} from '@lalapay/shared-utils';
import type {AgentAdminContext} from './agent-admin-scope';
import {canReadAgentAdmin} from './agent-admin-scope';
import {canReadAgentRank, readAgentOpsRanking, readAgentRankSummary, readAgentRankCell, type RankingDomain, type AgentOpsRankingRead} from './agent-ops-ranking';

export const agentOpsRankingCopy = {
  title: 'Agent performance', DEPOSIT: 'Deposit', WITHDRAWAL: 'Withdrawal', rank: 'Published rank',
  score: 'Performance score', confidence: 'Confidence (0–1)', probation: 'Probation', yes: 'Yes', no: 'No',
  period: 'Ranking period', version: 'Configuration version', calculated: 'Calculated',
  weight: 'Live routing weight changes with operating conditions. The scheduled run sets the published rank.',
  history: 'Previous published ranks', empty: 'No earlier published ranks.', unavailable: 'Unavailable',
  credit: 'Observed {time} UTC', time: '{time} UTC', ordinal: '#{rank}',
  summary: '{domain} {rank}', summaryPair: '{deposit} · {withdrawal}'
};
type Props = {context: AgentAdminContext; publicRef?: string; read?: AgentOpsRankingRead | null;
  copyPack?: Partial<Record<keyof typeof agentOpsRankingCopy, string>>};

export function AgentOpsRankSummary({context, read, copyPack, publicRef, domain}: Props & {domain?: RankingDomain}) {
  const t = createTranslator(agentOpsRankingCopy, copyPack);
  if (domain) {
    const cell = readAgentRankCell(context, domain, read, publicRef);
    if (!cell) return <>{t('unavailable')}</>;
    return <>
      <span>{t('ordinal', {rank: String(cell.rank)})}</span>
      {'confidence' in cell && <span> · {t('confidence')} {cell.confidence ?? t('unavailable')}</span>}
      {'probation' in cell && <span> · {t('probation')} {cell.probation == null ? t('unavailable') : t(cell.probation ? 'yes' : 'no')}</span>}
    </>;
  }
  const summary = readAgentRankSummary(context, read, publicRef);
  if (!summary) return <>{t('unavailable')}</>;
  const label = (domain: 'DEPOSIT' | 'WITHDRAWAL', rank: number | null) => t('summary',
    {domain: t(domain), rank: rank === null ? t('unavailable') : t('ordinal', {rank: String(rank)})});
  return <>{t('summaryPair', {deposit: label('DEPOSIT', summary.deposit), withdrawal: label('WITHDRAWAL', summary.withdrawal)})}</>;
}

export function AgentOpsRanking({context, read, copyPack, publicRef}: Props) {
  const id = useId();
  const t = createTranslator(agentOpsRankingCopy, copyPack);
  if (!canReadAgentRank(context) || !canReadAgentAdmin(context, 'agents.view_performance')) return null;
  const rows = readAgentOpsRanking(context, read, publicRef);
  type Snapshot = NonNullable<NonNullable<typeof rows>[number]['latest']>;
  const snapshot = (row: Snapshot) => <dl>
    <dt>{t('rank')}</dt><dd>{t('ordinal', {rank: String(row.rank)})}</dd>
    {'score' in row && <><dt>{t('score')}</dt><dd>{row.score ?? t('unavailable')}</dd></>}
    <dt>{t('confidence')}</dt><dd>{row.confidence ?? t('unavailable')}</dd>
    <dt>{t('probation')}</dt><dd>{row.probation === null ? t('unavailable') : t(row.probation ? 'yes' : 'no')}</dd>
    <dt>{t('period')}</dt><dd>{row.period}</dd>
    <dt>{t('version')}</dt><dd>{row.configVersion}</dd>
    <dt>{t('calculated')}</dt><dd><time dateTime={row.calculatedAt}>{t('time', {time: formatTimestamp(row.calculatedAt, 'UTC')})}</time></dd>
  </dl>;
  return <section aria-labelledby={id}>
    <h3 id={id}>{t('title')}</h3>
    {rows ? <>
      <p><time dateTime={context.asOf}>{t('credit', {time: formatTimestamp(context.asOf, 'UTC')})}</time></p>
      <p>{t('weight')}</p>
      {rows.map(row => <div key={row.domain}>
        <h4>{t(row.domain)}</h4>
        {row.latest ? snapshot(row.latest) : <p>{t('unavailable')}</p>}
        {'history' in row && <details><summary>{t('history')}</summary>
          {row.history ? (row.history.length ? <ol>{row.history.map(item => <li key={item.period}>{snapshot(item)}</li>)}</ol>
            : <p>{t('empty')}</p>) : <p>{t('unavailable')}</p>}
        </details>}
      </div>)}
    </> : <p>{t('unavailable')}</p>}
  </section>;
}
