import {describe, expect, it} from 'vitest';
import {playerWithdrawalOutcome, terminalWithdrawals} from '../apps/iframe-checkout/src/withdrawal-outcomes';

describe('player-visible terminal withdrawal samples', () => {
  const paid = terminalWithdrawals.withdrawalConfirmed;
  const cancelled = terminalWithdrawals.withdrawalCancelled;
  it('requires payout finality and only echoes a masked public suffix', () => {
    expect(playerWithdrawalOutcome(paid)).toMatchObject({status: 'confirmed', masked: '•••• ECHO'});
    for (const invalid of [
      null, {...paid, status: 'UNTRUSTED'}, {...paid, observedAt: '2100-02-29T10:00:00Z'},
      {...paid, observedAt: null}, {...paid, finality: null}, {...paid, finality: 'releaseFinal' as const},
      {...paid, destinationSuffix: 'DEMO-BANK-ECHO'}, {...paid, destinationSuffix: undefined},
      {...paid, category: 'destinationIssue' as const},
    ]) expect(playerWithdrawalOutcome(invalid)).toMatchObject({status: 'unavailable'});
  });
  it('requires release finality and an allowlisted player category', () => {
    expect(playerWithdrawalOutcome(cancelled)).toMatchObject({status: 'cancelled', category: 'destinationIssue'});
    expect(playerWithdrawalOutcome({...cancelled, category:'operational'})).toMatchObject({status: 'cancelled', category: 'operational'});
    for (const invalid of [
      {...cancelled, observedAt: 'invalid'}, {...cancelled, category: 'internal_reason'}, {...cancelled, finality: null}, {...cancelled, finality:'payoutFinal' as const},
      {...cancelled, category: undefined}, {...cancelled, destinationSuffix:'ECHO'},
    ]) expect(playerWithdrawalOutcome(invalid)).toMatchObject({status: 'unavailable'});
  });
});
