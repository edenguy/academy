import { describe, expect, it } from 'vitest';
import { correctCount, initialRunState, runReducer, type RunEvent, type RunState } from '../runMachine';

const run = (s: RunState, ...events: RunEvent[]) => events.reduce(runReducer, s);
const ans = (correct: boolean): RunEvent => ({ type: 'answered', correct });
const next = (total: number): RunEvent => ({ type: 'next', total });

describe('legal transitions', () => {
  it('starts asking question 0, or done when there are no questions', () => {
    expect(initialRunState(3)).toEqual({ kind: 'asking', i: 0, results: [], run: 0 });
    expect(initialRunState(0).kind).toBe('done');
  });

  it('asking -> answered records the verdict', () => {
    expect(runReducer(initialRunState(2), ans(true))).toEqual({ kind: 'answered', i: 0, results: [true], run: 0 });
  });

  it('answered -> asking moves to the next question', () => {
    const s = run(initialRunState(2), ans(false), next(2));
    expect(s).toEqual({ kind: 'asking', i: 1, results: [false], run: 0 });
  });

  it('answered -> done on the last question, staying on it', () => {
    const s = run(initialRunState(2), ans(true), next(2), ans(false), next(2));
    expect(s).toEqual({ kind: 'done', i: 1, results: [true, false], run: 0 });
    expect(correctCount(s.results)).toBe(1);
  });

  it('done -> asking on restart clears the run and bumps the key', () => {
    const done = run(initialRunState(1), ans(true), next(1));
    expect(done.kind).toBe('done');
    expect(runReducer(done, { type: 'restart' })).toEqual({ kind: 'asking', i: 0, results: [], run: 1 });
  });

  it('a one-question run goes asking -> answered -> done', () => {
    expect(run(initialRunState(1), ans(true), next(1)).kind).toBe('done');
  });
});

describe('illegal events are ignored (same object back)', () => {
  const asking = initialRunState(3);
  const answered = run(asking, ans(true));
  const done = run(initialRunState(1), ans(true), next(1));

  it('asking ignores next (Next is disabled until a verdict) and restart', () => {
    expect(runReducer(asking, next(3))).toBe(asking);
    expect(runReducer(asking, { type: 'restart' })).toBe(asking);
  });

  it('answered ignores a second verdict and restart', () => {
    expect(runReducer(answered, ans(false))).toBe(answered);
    expect(runReducer(answered, { type: 'restart' })).toBe(answered);
  });

  it('done ignores answered and next', () => {
    expect(runReducer(done, ans(true))).toBe(done);
    expect(runReducer(done, next(1))).toBe(done);
  });

  it('an empty run stays done', () => {
    const empty = initialRunState(0);
    expect(runReducer(empty, ans(true))).toBe(empty);
  });
});
