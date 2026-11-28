import {createContext,useContext,useMemo,type ReactNode} from 'react';
import {createTranslator} from '@lalapay/shared-utils';

/** Existing English component copy. Callers may supply reviewed translations; no language catalog is inferred. */
export const componentCopy={
 tabsEmpty:'No sections available.',close:'Close',unavailable:'Unavailable',notConfigured:'Not configured',stale:'Stale',
 severeKeyboard:'Escape cancels. Use Space to activate a focused button; Enter will not confirm.',checkingResult:'Checking result…',
 uploadIncomplete:'Upload incomplete',uploadScanPending:'Upload complete · scan pending',uploadClean:'Scan complete',uploadRejected:'File rejected',
 revisionTitle:'A corrected statement is available',revisionBody:'The displayed revision remains unchanged.',revisionAction:'View revision {revision}',
 skip:'Skip to content',home:'LalaPay home',brand:'LalaPay',brandMark:'L'
};
export type ComponentCopyPack=Partial<Record<keyof typeof componentCopy,string>>;
const CopyContext=createContext<ComponentCopyPack>({});
export function DesignSystemCopyProvider({pack,children}:{pack:ComponentCopyPack;children:ReactNode}){
 return <CopyContext.Provider value={pack}>{children}</CopyContext.Provider>;
}
export function useComponentText(){const pack=useContext(CopyContext);return useMemo(()=>createTranslator(componentCopy,pack),[pack]);}
