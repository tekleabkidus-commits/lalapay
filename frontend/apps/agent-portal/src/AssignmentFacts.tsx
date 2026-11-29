import React from 'react';
import {StatusBadge} from '@lalapay/design-system';

export function AssignmentFacts({status,fields}: {
  status: string; fields: ReadonlyArray<readonly [string,string]>;
}) {
  return <><StatusBadge label={status}/><dl>{fields.map(([label,value],i) =>
    <React.Fragment key={i}><dt>{label}</dt><dd>{value}</dd></React.Fragment>)}</dl></>;
}
