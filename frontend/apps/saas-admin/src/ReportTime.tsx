import React from 'react';
export function Instant({value}: {value: string}) {
  return <time dateTime={value}>{value.replace('T',' ').replace(/Z$|\+00:00$/, ' UTC')}</time>;
}
