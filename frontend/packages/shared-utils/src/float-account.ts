export interface FloatAccountScope {
  tenant:string; agent:string; account:string; currency:string; minorUnits:number; revision:number; asOf:string;
}
export const floatFields = ['ledger_balance','routing_exposure','hard_hold','available_float'] as const;
export type FloatAccountAmounts = Record<typeof floatFields[number],string>;
export type FloatAccountSnapshot = Readonly<FloatAccountScope & FloatAccountAmounts>;

const account = {tenant:'tenant-demo',agent:'agent-demo',account:'account-float-demo',currency:'ETB',minorUnits:2};
// Independent synthetic reads. No movement, transaction or component identity is inferred from a revision change.
export const floatAccountExamples = {
  current:{...account,revision:7,asOf:'2026-09-18T09:00:00Z',ledger_balance:'12500.75',routing_exposure:'1800.25',hard_hold:'700.50',available_float:'10000.00'},
  replacement:{...account,revision:8,asOf:'2026-09-18T09:12:00Z',ledger_balance:'12500.75',routing_exposure:'1300.25',hard_hold:'700.50',available_float:'10500.00'},
  zero:{...account,agent:'agent-float-zero',account:'account-float-zero',revision:0,asOf:'2026-09-18T09:05:00Z',
    ledger_balance:'0.00',routing_exposure:'0.00',hard_hold:'0.00',available_float:'0.00'},
} as const satisfies Record<string,FloatAccountSnapshot>;
