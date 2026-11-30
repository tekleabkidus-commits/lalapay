import React from 'react';
import {renderToStaticMarkup} from 'react-dom/server';
import {expect, it} from 'vitest';
import {DepositStatus} from '../apps/iframe-checkout/src/DepositStatus';
import {appCopy} from '../apps/iframe-checkout/src/app-copy';
import {depositPreviews, type DepositPreview} from '../apps/iframe-checkout/src/deposit-preview';
import {createTranslator} from '@lalapay/shared-utils';

const t = createTranslator(appCopy);

it('withholds invalid observations and receipts in current and stale views', () => {
  const bad:DepositPreview[] = [
    {...depositPreviews.submitted, submittedAt:'2026-09-10T10:02:00.0000001Z'},
    {...depositPreviews.submitted, submittedAt:''},
    {...depositPreviews.submitted, observedAt:'2026-02-30T10:05Z'},
    {...depositPreviews.confirmedExact, observedAt:'yesterday'},
    {...depositPreviews.confirming, observedAt:'2026-09-10T10:05:00+03:00'},
    {...depositPreviews.paymentWindowExpired, observedAt:''},
    {...depositPreviews.paymentNotFound, observedAt:undefined as unknown as string},
  ];
  for (const deposit of bad) {
    for (const stale of [false, true]) {
      const html = renderToStaticMarkup(React.createElement(DepositStatus, {deposit, stale, t}));
      expect(html).toContain('Deposit status unavailable');
      expect(html).not.toMatch(/<time|ETB|Payment confirmed|minute|NaN|payment method/i);
    }
  }
});

it('accepts equal instants across UTC spellings', () => {
  const deposit = {...depositPreviews.submitted, submittedAt:'2026-09-09T24:00Z', observedAt:'2026-09-10T00:00:00.000+00:00'};
  const html = renderToStaticMarkup(React.createElement(DepositStatus, {deposit, stale:false, t}));
  expect(html).toContain('0 minutes');
  expect(html).toContain('<time');
});
