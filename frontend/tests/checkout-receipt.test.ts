import {describe, expect, it} from 'vitest';
import {formatReceiptAmounts} from '../apps/iframe-checkout/src/DepositStatus';
import {depositPreviews} from '../apps/iframe-checkout/src/deposit-preview';

describe('confirmed checkout receipt', () => {
  it('formats supplied positive decimals independently without rounding or converting one into the other', () => {
    expect(formatReceiptAmounts({...depositPreviews.confirmedExact, requested: '9007199254740993.009', credited: '0.001', currency: 'USD'}))
      .toEqual({requested: '9,007,199,254,740,993.009 USD', credited: '0.001 USD'});
  });

  it('withholds the monetary pair if either source decimal or the currency is unusable', () => {
    for (const field of ['requested', 'credited']) {
      for (const value of [500, null, '0.00', '-1.00', '1e3', '1,000', ['500.00']]) {
        expect(formatReceiptAmounts({...depositPreviews.confirmedExact, [field]: value})).toBeNull();
      }
    }
    for (const currency of [null, 'etb', ['ETB']]) {
      expect(formatReceiptAmounts({...depositPreviews.confirmedExact, currency: currency as string})).toBeNull();
    }
  });
});
