import { describe, expect, it } from 'vitest';
import { lessonPosition } from './position';

const L = ['a', 'b', 'c', 'd'].map((id) => ({ id }));

describe('lessonPosition', () => {
  it('says which lesson of how many, and how many come after', () => {
    const p = lessonPosition(L, 'b', {})!;
    expect([p.n, p.total, p.after]).toEqual([2, 4, 2]);
  });
  it('the last lesson has none after it', () => {
    expect(lessonPosition(L, 'd', {})!.after).toBe(0);
  });
  it('marks completed lessons done, the current one current, the rest todo', () => {
    const p = lessonPosition(L, 'c', { a: 1, d: 5 })!;
    expect(p.segments.map((s) => s.state)).toEqual(['done', 'todo', 'current', 'done']);
  });
  it('a finished current lesson still reads as current', () => {
    expect(lessonPosition(L, 'a', { a: 1 })!.segments[0]?.state).toBe('current');
  });
  it('an unknown id has no position, and an empty course too', () => {
    expect(lessonPosition(L, 'zzz', {})).toBeNull();
    expect(lessonPosition([], 'a', {})).toBeNull();
  });
});
