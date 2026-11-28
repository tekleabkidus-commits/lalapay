import {LifecyclePanel} from './LifecyclePanel';
import {lifecycleCopy} from './lifecycle-copy';
import {createTranslator} from '@lalapay/shared-utils';
import {interactionCopy} from './interaction-copy';
import {useState} from 'react';
import {ERROR_CATALOG,mapProblem,STATE_FIXTURES,stateFixtures,type ProblemCopyPack,type StateCopyPack} from '@lalapay/api-client';
import {Button,ChoiceField,Notice,StatusBadge} from '@lalapay/design-system';
export function InteractionGallery({copyPack={},problemCopy={},stateCopy={},lifecycleCopyPack={}}:{copyPack?:Partial<Record<keyof typeof interactionCopy,string>>;problemCopy?:ProblemCopyPack;stateCopy?:StateCopyPack;lifecycleCopyPack?:Partial<Record<keyof typeof lifecycleCopy,string>>}){const t=createTranslator(interactionCopy,copyPack);
 const [problem,setProblem]=useState('STALE_RESOURCE_VERSION'),[dataState,setDataState]=useState<string>(STATE_FIXTURES[0].id);
 const displayStates=stateFixtures(stateCopy);const stateFixture=displayStates.find(f=>f.id===dataState)!;const safe=mapProblem({code:problem,correlation_id:'fixture-support-reference'},[],problemCopy);
 return <section id="interaction-standard"><div className="section-heading"><h2>{t('intentAndErrorInteractionStandard')}</h2><span className="micro">{t('u004SyntheticTransitions')}</span></div><Notice title={t('contractOnlyStateMachine')}>{t('controlsBelowDriveInMemoryTestFixtures')}</Notice><div className="grid"><LifecyclePanel copyPack={copyPack} lifecycleCopyPack={lifecycleCopyPack}/>
 <div className="panel"><h3>{t('catalogErrorBehavior')}</h3><ChoiceField label={t('errorCatalogCode')} value={problem} onChange={setProblem} options={Object.keys(ERROR_CATALOG).map(code=>({value:code,label:code}))}/><Notice title={safe.title}>{safe.guidance}</Notice><details><summary>{t('supportDetails')}</summary><p>{safe.supportCorrelationId}</p></details><ChoiceField label={t('fixtureDataState')} value={dataState} onChange={setDataState} options={displayStates.map(f=>({value:f.id,label:f.title}))}/><Notice title={stateFixture.title}>{stateFixture.detail}</Notice></div></div></section>;
}
