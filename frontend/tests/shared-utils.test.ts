import {describe,it,expect} from 'vitest';
import {formatMoney,formatTimestamp,safeExternalUrl,createTranslator} from '../packages/shared-utils/src/index';
describe('display-only boundaries',()=>{
  it('preserves long exact decimals, negative and true zero; never coalesces null',()=>{
    expect(formatMoney('999999999999999999999.123456','ETB','en-US')).toBe('999,999,999,999,999,999,999.123456 ETB');
    expect(formatMoney('-0.50','ETB','en-US')).toBe('−0.50 ETB');
    expect(formatMoney('0.00','ETB','en-US')).toBe('0.00 ETB');
    expect(formatMoney(null,'ETB')).toBe('Unavailable');
    expect(()=>formatMoney('1e8','ETB')).toThrow();
  });
  it('uses an explicit time zone and rejects a local timestamp',()=>{
    expect(formatTimestamp('2026-09-08T21:00:00Z','Africa/Addis_Ababa','en-US')).toContain('Sep 9, 2026');
    expect(()=>formatTimestamp('2026-09-08T21:00:00','Africa/Addis_Ababa')).toThrow();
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
