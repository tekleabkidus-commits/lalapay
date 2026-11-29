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

describe('balance hold projections', () => {
  const observedAt = '2026-09-10T11:00:00Z';
  it('keeps an unresolved hold pending without disclosing the provider observation', () => {
    const result = playerWithdrawalOutcome({status:'HOLD_PENDING', observedAt, providerMessage:'private example'});
    expect(result).toMatchObject({status:'holdPending', observedAt});
    expect(result).not.toHaveProperty('providerMessage');
  });
  it.each(['balance', 'provider'])('projects only a definitive player-safe failure class %s', failureClass => {
    expect(playerWithdrawalOutcome({status:'HOLD_FAILED', observedAt, failureClass})).toMatchObject({status:'holdFailed', failureClass});
  });
  it('withholds contradictory, unknown or undated hold outcomes', () => {
    for (const input of [
      {status:'HOLD_PENDING', observedAt, failureClass:'balance'},
      {status:'HOLD_FAILED', observedAt, failureClass:'timeout'}, {status:'HOLD_FAILED', observedAt},
      {status:'HOLD_FAILED', observedAt, failureClass:'provider', finality:'releaseFinal'},
      {status:'HOLD_FAILED', observedAt:'invalid', failureClass:'provider'},
    ]) expect(playerWithdrawalOutcome(input)).toEqual({status:'unavailable'});
  });
});
