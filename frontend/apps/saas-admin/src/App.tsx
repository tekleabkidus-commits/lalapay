import {CompanyDirectory, companyCopy, type CompanyPack} from './CompanyDirectory';
import {directoryAccess} from './company-directory';
import {PortfolioDashboard, type Example, type PortfolioPack} from './PortfolioDashboard';
import {portfolioExamples} from './portfolio-fixtures';
import {hasPortfolioAccess, type PortfolioView} from './portfolio';
import {hasProtectedReasonAccess, ProtectedReasons} from './ProtectedReasons';
import './reasons.css';
import {DocumentTitle} from '@lalapay/design-system';
import {createTranslator} from '@lalapay/shared-utils';
import {appCopy} from './app-copy';
import React,{useState} from 'react';
import {AppFrame,Button,Metric,Notice,ResponsiveTable,StatusBadge} from '@lalapay/design-system';
import '@lalapay/design-system/styles.css';
interface AppProps {
  protectedView?: React.ComponentProps<typeof ProtectedReasons>['view'];
  reasonCopyPack?: React.ComponentProps<typeof ProtectedReasons>['copyPack'];
  companyCopyPack?: CompanyPack;
  portfolioView?: PortfolioView | null;
  portfolioCopyPack?: PortfolioPack;
  copyPack?: Partial<Record<keyof typeof appCopy,string>>;
}
export function App(props: AppProps) {
 const {protectedView, reasonCopyPack, companyCopyPack, portfolioView, portfolioCopyPack, copyPack={}} = props;
 const hasAuthorityProp = Object.hasOwn(props,'protectedView') || Object.hasOwn(props,'portfolioView');
 const [receivedAuthority, setReceivedAuthority] = useState(hasAuthorityProp);
 if (hasAuthorityProp && !receivedAuthority) setReceivedAuthority(true);
 // A mounted controlled app cannot regain demonstration privileges when its inputs disappear.
 const demo = !hasAuthorityProp && !receivedAuthority;
 const incompatible = protectedView && portfolioView && (protectedView.realm !== 'saas' || portfolioView.realm !== 'saas'
   || protectedView.operator !== portfolioView.operator);
 const reasons = demo ? undefined : incompatible ? null : protectedView ?? null;
 const t = createTranslator(appCopy,copyPack);
 const [refreshed,setRefreshed] = useState(false);
 const [example,setExample] = useState<Example>('current');
 const portfolio = demo ? portfolioExamples[example] : incompatible ? null : portfolioView ?? null;
 const showAvailabilityExamples = demo && example === 'current';
 const operational = hasPortfolioAccess(portfolio,'operational');
 const commercial = hasPortfolioAccess(portfolio,'commercial');
 return <AppFrame appName={t('saasAdministration')} environmentLabel={t('u0ContractFixtures')} nav={<>
   {directoryAccess(portfolio) && <a href="#companies">{companyCopyPack?.companies ?? companyCopy.companies}</a>}
   {(operational || commercial || demo) && <a href="#business-performance">{t('businessPerformance')}</a>}
   {(demo || hasProtectedReasonAccess(reasons)) && <a href="#protected-reasons">{t('protectedReasons')}</a>}<a href="#availability">{t('metricAvailability')}</a>
   <a href="#boundaries">{t('platformBoundaries')}</a></>}>
 <DocumentTitle title={t('documentTitle')}/><div className="page-heading"><div><p className="eyebrow">{t('foundationReviewPlatformOperations')}</p><h1>{t('availabilityIsPartOfTheNumber')}</h1><p className="lead">{t('keepOperationalAndCommercialProjectionsSeparateWith')}</p></div><Button onClick={()=>setRefreshed(true)}>{t('refreshFixture')}</Button></div>
 <Notice title={t('localComponentReview')}>{t('noSaasIdentityCrossTenantDataSource')}</Notice><p className="hint" role="status">{refreshed?t('fixtureReviewedNoDataSourceWasQueried'):''}</p>
 <CompanyDirectory view={portfolio} copyPack={companyCopyPack}/>
 <PortfolioDashboard view={portfolio} example={demo?example:undefined} onExample={setExample} copyPack={portfolioCopyPack}/>
 <ProtectedReasons view={reasons} copyPack={reasonCopyPack}/>
 <section id="availability"><div className="grid grid--three">{showAvailabilityExamples && commercial && <Metric label={t('commercialRevenue')} amount={null} currency="ETB" state="NOT_CONFIGURED" basis={t('commercialSourceHasNotBeenConfigured')}/>} {showAvailabilityExamples && operational && <><Metric label={t('trueZeroFixture')} amount="0.00" currency="ETB" state="AVAILABLE" basis={t('readOnlySourceProjectionEtbOnly')}/><Metric label={t('staleProjectionFixture')} amount="1000.00" currency="ETB" state="STALE" basis={t('noAggregationOrCurrencyConversion')} asOf={t('illustrativeSavedObservation')}/></>}</div><ResponsiveTable caption={t('metricAvailabilityContract')} columns={[t('availability'),t('valueBehavior'),t('sourceContext')]} rows={[{key:'available',cells:[<StatusBadge label={t('available')} tone="positive"/>,t('renderTheSuppliedValue'),t('includeSourceAndAsOf')]},{key:'unconfigured',cells:[<StatusBadge label={t('notConfigured')}/>,t('renderNoNumber'),t('explainMissingCommercialSource')]},{key:'unavailable',cells:[<StatusBadge label={t('unavailable')} tone="warning"/>,t('renderNoNumber'),t('explainTheUnavailableSource')]}]}/></section>
 <section className="panel spaced-panel" id="boundaries"><h2>{t('separateOperationalScope')}</h2><p>{t('tenantBusinessUsersDoNotGainTechnical')}</p><Notice title={t('sourceRequirementsRemainOpen')}>{t('noPricingSystemCrossCurrencyTotalOr')}</Notice></section>
 </AppFrame>;}
