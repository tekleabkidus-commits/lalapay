import {describe,it,expect} from 'vitest';
import {compareUtcTimestamps,isCalendarDate,formatMoney,formatTimestamp,safeExternalUrl,createTranslator} from '../packages/shared-utils/src/index';
describe('display-only boundaries',()=>{
  it('preserves long exact decimals, negative and true zero; never coalesces null',()=>{
    expect(formatMoney('999999999999999999999.123456','ETB','en-US')).toBe('999,999,999,999,999,999,999.123456 ETB');
    expect(formatMoney('-0.50','ETB','en-US')).toBe('−0.50 ETB');
    expect(formatMoney('0.00','ETB','en-US')).toBe('0.00 ETB');
    expect(formatMoney(null,'ETB')).toBe('Unavailable');
    expect(()=>formatMoney('1e8','ETB')).toThrow();
    expect(()=>formatMoney('0.00',['ETB'] as unknown as string)).toThrow('Invalid decimal-string display input');
    expect(()=>formatMoney(0 as unknown as string,'ETB')).toThrow('Invalid decimal-string display input');
  });
  it('uses an explicit time zone and rejects a local timestamp',()=>{
    expect(formatTimestamp('2026-09-08T21:00:00Z','Africa/Addis_Ababa','en-US')).toContain('Sep 9, 2026');
    expect(()=>formatTimestamp('2026-09-08T21:00:00','Africa/Addis_Ababa')).toThrow();
  });
  it('preserves UTC precision and validates Gregorian dates before formatting',()=>{
    expect(isCalendarDate('2000-02-29')).toBe(true);
    expect(isCalendarDate('1900-02-29')).toBe(false);
    expect(isCalendarDate('2026-04-31')).toBe(false);
    const prefix='2024-02-29T23:59:59';
    expect(compareUtcTimestamps(prefix+'.00000009Z',prefix+'.0000001Z')).toBeLessThan(0);
    expect(compareUtcTimestamps(prefix+'.1200Z',prefix+'.12+00:00')).toBe(0);
    expect(compareUtcTimestamps('2024-02-29T24:00:00.000Z','2024-03-01T00:00Z')).toBe(0);
    for(const utc of ['2026-02-30T01:00Z','2024-02-29T24:00:00.0001Z','Feb 29 2024 12:00 GMTZ',prefix+'+03:00',prefix+'-00:00']){
      expect(()=>formatTimestamp(utc,'UTC')).toThrow();
    }
    for(const zone of [undefined as unknown as string,'','+03:00','Unknown/History']){
      expect(()=>formatTimestamp(prefix+'Z',zone)).toThrow();
    }
  });
  it('rejects executable and insecure URLs',()=>{
    expect(safeExternalUrl('javascript:alert(1)')).toBeNull();
    expect(safeExternalUrl('http://example.test')).toBeNull();
    expect(safeExternalUrl('https://example.test')).toBe('https://example.test/');
  });
  it('allows tenant copy packs without rendering markup',()=>{
    const t=createTranslator({title:'Hello {name}'},{title:'Welcome {name}'});
    expect(t('title',{name:'<img>'})).toBe('Welcome <img>');
  });
});
