import { describe, expect, it } from 'vitest';
import { mergeSelfCheck, sanitiseSelfCheck, withMark } from '../selfCheck';

describe('sanitiseSelfCheck', () => {
  it('turns a missing or non-object value into {}', () => {
    for (const bad of [undefined, null, 5, 'x', [], true]) expect(sanitiseSelfCheck(bad)).toEqual({});
  });

  it('keeps valid entries', () => {
    const ok = { '01-vectors-intro': { 1: 'knew', 6: 'review' }, '02-linear-combination': { 20: 'knew' } };
    expect(sanitiseSelfCheck(ok)).toEqual(ok);
  });

  it('drops a lesson id that does not match the id pattern', () => {
    expect(sanitiseSelfCheck({ 'area-under-curve': { 1: 'knew' }, '1-x': { 1: 'knew' }, '01-Bad': { 1: 'knew' } })).toEqual({});
  });

  it('drops keys that are not integers from 1 to 20', () => {
    const out = sanitiseSelfCheck({ '01-a': { 0: 'knew', 21: 'knew', '1.5': 'knew', x: 'knew', '-1': 'knew', 2: 'knew' } });
    expect(out).toEqual({ '01-a': { 2: 'knew' } });
  });

  it('drops values other than knew and review', () => {
    const out = sanitiseSelfCheck({ '01-a': { 1: 'yes', 2: true, 3: null, 4: 'review', 5: 'KNEW' } });
    expect(out).toEqual({ '01-a': { 4: 'review' } });
  });

  it('drops a lesson whose marks are all invalid, and one whose marks are not an object', () => {
    expect(sanitiseSelfCheck({ '01-a': { 1: 'bad' }, '02-b': 'nope', '03-c': [] })).toEqual({});
  });
});

describe('mergeSelfCheck', () => {
  it('unions lessons and questions; in-memory marks win per question', () => {
    const saved = { '01-a': { 1: 'knew', 2: 'review' }, '02-b': { 1: 'knew' } } as const;
    const current = { '01-a': { 2: 'knew', 3: 'review' }, '03-c': { 1: 'review' } } as const;
    expect(mergeSelfCheck(saved as never, current as never)).toEqual({
      '01-a': { 1: 'knew', 2: 'knew', 3: 'review' },
      '02-b': { 1: 'knew' },
      '03-c': { 1: 'review' },
    });
  });

  it('handles empty sides', () => {
    expect(mergeSelfCheck({}, {})).toEqual({});
    expect(mergeSelfCheck({ '01-a': { 1: 'knew' } }, {})).toEqual({ '01-a': { 1: 'knew' } });
  });
});

describe('withMark', () => {
  it('sets and changes a mark without touching the input', () => {
    const a = { '01-a': { 1: 'knew' as const } };
    const b = withMark(a, '01-a', 1, 'review');
    expect(b).toEqual({ '01-a': { 1: 'review' } });
    expect(a).toEqual({ '01-a': { 1: 'knew' } });
    expect(withMark(a, '02-b', 4, 'knew')).toEqual({ '01-a': { 1: 'knew' }, '02-b': { 4: 'knew' } });
  });
});
