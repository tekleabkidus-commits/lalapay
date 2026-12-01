import React,{useState} from 'react';
import {Button,ChoiceField,Notice} from '@lalapay/design-system';
import {createTranslator,formatTimestamp} from '@lalapay/shared-utils';
import {relatedWindows} from './related-deposit-fixtures';
import {allowsRelated,relatedCandidates,suppliedPlayer,type RelatedWindow} from './related-deposit-projection';

export const relatedCopy={
  title:'Late-payment support',intro:'Review a closed routed deposit that could be referenced in a manual deposit.',
  scenario:'Player lookup example',first:'Sample player A',second:'Sample player B',empty:'No related deposits',stale:'Stale sample',
  unavailable:'Missing identity result',missing:'Player verification unavailable',missingHelp:'A fresh, scoped player lookup result is required.',
  identity:'Player identity',name:'Masked name',playerId:'Masked player ID',confirm:'This is the correct player',
  change:'Review player identity again',related:'Related routed deposits',none:'No eligible deposits for this player.',
  required:'This tenant requires a related deposit for manual deposit entry.',optional:'Related deposit selection is optional for this tenant.',
  select:'Related deposit',choose:'Choose a deposit',requested:'Original requested amount',method:'Payment method',bank:'Bank transfer',wallet:'Mobile money',
  EXPIRED:'Expired',PAYMENT_NOT_FOUND:'Payment not found',closed:'Closed at',status:'Routed deposit status',
  note:'Selecting a record for review does not link it or verify that money was received.',
};
type Translate=ReturnType<typeof createTranslator<typeof relatedCopy>>;
type Example=keyof typeof relatedWindows;
export function RelatedDepositReview({fixture,copyPack}:{fixture?:RelatedWindow|null;copyPack?:Partial<typeof relatedCopy>}) {
  const [example,setExample]=useState<Example>('first');
  const view=fixture===undefined?relatedWindows[example]:fixture;
  const t=createTranslator(relatedCopy,copyPack);
  if(!allowsRelated(view))return null;
  const player=suppliedPlayer(view);
  return <section id="late-payment-support" className="panel spaced-panel" aria-label={t('title')}>
    <h2>{t('title')}</h2><p>{t('intro')}</p>
    {fixture===undefined&&<ChoiceField label={t('scenario')} value={example}
      options={(Object.keys(relatedWindows) as Example[]).map(key=>({value:key,label:t(key)}))}
      onChange={key=>setExample(Object.hasOwn(relatedWindows,key)?key as Example:'unavailable')}/>}
    {player?<Review key={JSON.stringify([example,view.session,view.tenant,view.agent,view.provider,view.revision,view.observedAt,view.linkRequired,
      player.player,player.observedAt,player.maskedId,player.maskedName])} view={view} player={player} t={t}/>
      :<Notice title={t('missing')}>{t('missingHelp')}</Notice>}
  </section>;
}
function Review({view,player,t}:{view:RelatedWindow;player:NonNullable<ReturnType<typeof suppliedPlayer>>;t:Translate}) {
  const [confirmed,setConfirmed]=useState(false);
  const rows=confirmed?relatedCandidates(view,player.player):[];
  return <div><h3>{t('identity')}</h3><dl>
    <dt>{t('name')}</dt><dd>{player.maskedName}</dd>
    <dt>{t('playerId')}</dt><dd>{player.maskedId}</dd>
  </dl>
    <Button onClick={()=>setConfirmed(!confirmed)}>{t(confirmed?'change':'confirm')}</Button>
    {confirmed&&<Picker key={JSON.stringify(rows)} rows={rows} linkRequired={view.linkRequired} t={t}/>}
  </div>;
}
function Picker({rows,linkRequired,t}:{rows:ReturnType<typeof relatedCandidates>;linkRequired:boolean;t:Translate}){
  const [selected,setSelected]=useState('');
  const row=rows.find(item=>item.reference===selected);
  return <div><h3>{t('related')}</h3><p>{t(linkRequired?'required':'optional')}</p>
    {rows.length?<ChoiceField label={t('select')} value={row?.reference??''}
      options={[{value:'',label:t('choose')},...rows.map(item=>({value:item.reference,label:item.reference}))]} onChange={setSelected}/>
      :<p>{t('none')}</p>}
    {row&&<><dl><dt>{t('status')}</dt><dd>{t(row.status)}</dd>
      <dt>{t('requested')}</dt><dd>{row.requested}</dd><dt>{t('method')}</dt><dd>{t(row.method)}</dd>
      <dt>{t('closed')}</dt><dd><time dateTime={row.closedAt}>{formatTimestamp(row.closedAt,'UTC')} UTC</time></dd></dl>
      <p>{t('note')}</p></>}
  </div>;
}
