import { describe, expect, it } from 'vitest';
import { currentToast, initialToastState, toastReducer, type ToastEvent, type ToastState } from './toastMachine';

const sync = (ids: string[], hydrated = true): ToastEvent => ({ type: 'sync', hydrated, ids });
const run = (s: ToastState, ...events: ToastEvent[]) => events.reduce(toastReducer, s);

describe('legal transitions', () => {
  it('waits while the store is not hydrated, whatever it holds', () => {
    expect(toastReducer(initialToastState, sync(['a'], false))).toBe(initialToastState);
  });

  it('hydration takes the baseline: existing achievements are seen, nothing is queued', () => {
    const s = toastReducer(initialToastState, sync(['a', 'b']));
    expect(s).toEqual({ kind: 'watching', seen: ['a', 'b'], queue: [] });
    expect(currentToast(s)).toBeUndefined();
  });

  it('an empty map still ends the waiting phase', () => {
    expect(toastReducer(initialToastState, sync([]))).toEqual({ kind: 'watching', seen: [], queue: [] });
  });

  it('new ids are queued once, in order, and joined to seen', () => {
    const s = run(initialToastState, sync(['a']), sync(['a', 'b', 'c']));
    expect(s).toEqual({ kind: 'watching', seen: ['a', 'b', 'c'], queue: ['b', 'c'] });
    expect(currentToast(s)).toBe('b');
  });

  it('dismiss drops the head; the next one shows', () => {
    const s = run(initialToastState, sync([]), sync(['x', 'y']), { type: 'dismiss' });
    expect(currentToast(s)).toBe('y');
    expect(currentToast(toastReducer(s, { type: 'dismiss' }))).toBeUndefined();
  });

  it('seen never shrinks: an id earned again after a reset is not announced twice', () => {
    const s = run(initialToastState, sync([]), sync(['a']), { type: 'dismiss' }, sync([]), sync(['a']));
    expect(s).toEqual({ kind: 'watching', seen: ['a'], queue: [] });
  });
});

describe('illegal events are ignored (same object back)', () => {
  it('dismiss while waiting', () => {
    expect(toastReducer(initialToastState, { type: 'dismiss' })).toBe(initialToastState);
  });

  it('dismiss with an empty queue', () => {
    const s = run(initialToastState, sync(['a']));
    expect(toastReducer(s, { type: 'dismiss' })).toBe(s);
  });

  it('a repeated sync with nothing new (e.g. a double effect run)', () => {
    const s = run(initialToastState, sync(['a']), sync(['a', 'b']));
    expect(toastReducer(s, sync(['a', 'b']))).toBe(s);
  });

  it('a sync while not hydrated cannot queue anything once watching', () => {
    const s = run(initialToastState, sync(['a']));
    expect(toastReducer(s, sync(['a', 'z'], false))).toBe(s);
  });
});
