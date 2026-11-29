import { describe, expect, it } from 'vitest';
import type { BenchQuestion } from '../content/types';
import { canCheckDraft, initialQuizState, isAnswerCorrect, quizReducer, type QuizEvent, type QuizState } from './quizMachine';

const answering = (over: Partial<Extract<QuizState, { kind: 'answering' }>> = {}): QuizState => ({
  kind: 'answering',
  index: 0,
  choice: null,
  text: '',
  wiggle: 0,
  ...over,
});
const run = (s: QuizState, ...events: QuizEvent[]) => events.reduce(quizReducer, s);

describe('initialQuizState', () => {
  it('opens on the first question, or finished when there are none', () => {
    expect(initialQuizState(3)).toEqual(answering());
    expect(initialQuizState(0)).toEqual({ kind: 'finished', wiggle: 0 });
  });
});

describe('legal transitions', () => {
  it('answering: choose and edit update the draft and stay answering', () => {
    expect(quizReducer(answering(), { type: 'choose', choice: 2 })).toEqual(answering({ choice: 2 }));
    expect(quizReducer(answering(), { type: 'edit', text: '4,5' })).toEqual(answering({ text: '4,5' }));
  });

  it('answering: a right check goes to right, a wrong one to wrong and bumps wiggle', () => {
    expect(quizReducer(answering({ choice: 1 }), { type: 'check', correct: true })).toEqual({
      kind: 'right', index: 0, choice: 1, text: '', wiggle: 0,
    });
    expect(quizReducer(answering({ choice: 1 }), { type: 'check', correct: false })).toEqual({
      kind: 'wrong', index: 0, choice: 1, text: '', wiggle: 1,
    });
  });

  it('wrong: changing the answer unchecks it; retry keeps the draft', () => {
    const wrong = run(answering({ choice: 0, text: '7' }), { type: 'check', correct: false });
    expect(quizReducer(wrong, { type: 'choose', choice: 3 })).toEqual(answering({ choice: 3, text: '7', wiggle: 1 }));
    expect(quizReducer(wrong, { type: 'edit', text: '8' })).toEqual(answering({ choice: 0, text: '8', wiggle: 1 }));
    expect(quizReducer(wrong, { type: 'retry' })).toEqual(answering({ choice: 0, text: '7', wiggle: 1 }));
  });

  it('right: editing the numeric field goes back to answering (long-standing behavior)', () => {
    const right = run(answering({ text: '4' }), { type: 'check', correct: true });
    expect(quizReducer(right, { type: 'edit', text: '45' })).toEqual(answering({ text: '45' }));
  });

  it('right: next moves to a blank next question, keeping wiggle', () => {
    const right = run(answering({ choice: 1, wiggle: 2 }), { type: 'check', correct: true });
    expect(quizReducer(right, { type: 'next', total: 3 })).toEqual(answering({ index: 1, wiggle: 2 }));
  });

  it('right: next on the last question finishes', () => {
    const right = run(answering({ index: 2, wiggle: 1 }), { type: 'check', correct: true });
    expect(quizReducer(right, { type: 'next', total: 3 })).toEqual({ kind: 'finished', wiggle: 1 });
  });

  it('finished: retake restarts at question 0 with a blank draft', () => {
    expect(quizReducer({ kind: 'finished', wiggle: 4 }, { type: 'retake' })).toEqual(answering({ wiggle: 4 }));
  });

  it('plays a whole two-question quiz with one retry', () => {
    let s = initialQuizState(2);
    s = run(s, { type: 'choose', choice: 0 }, { type: 'check', correct: false }, { type: 'retry' });
    expect(s.kind).toBe('answering');
    s = run(s, { type: 'choose', choice: 1 }, { type: 'check', correct: true }, { type: 'next', total: 2 });
    expect(s).toEqual(answering({ index: 1, wiggle: 1 }));
    s = run(s, { type: 'edit', text: '3' }, { type: 'check', correct: true }, { type: 'next', total: 2 });
    expect(s).toEqual({ kind: 'finished', wiggle: 1 });
  });
});

describe('illegal events are ignored (same object back)', () => {
  const right = run(answering({ choice: 1 }), { type: 'check', correct: true });
  const wrong = run(answering({ choice: 1 }), { type: 'check', correct: false });
  const finished: QuizState = { kind: 'finished', wiggle: 0 };

  it('answering ignores retry, next and retake', () => {
    const s = answering();
    for (const e of [{ type: 'retry' }, { type: 'next', total: 3 }, { type: 'retake' }] as QuizEvent[]) expect(quizReducer(s, e)).toBe(s);
  });

  it('wrong ignores check, next and retake (a wrong answer cannot be advanced)', () => {
    for (const e of [{ type: 'check', correct: true }, { type: 'next', total: 3 }, { type: 'retake' }] as QuizEvent[]) expect(quizReducer(wrong, e)).toBe(wrong);
  });

  it('right ignores choose (options lock), check, retry and retake', () => {
    for (const e of [{ type: 'choose', choice: 0 }, { type: 'check', correct: false }, { type: 'retry' }, { type: 'retake' }] as QuizEvent[]) {
      expect(quizReducer(right, e)).toBe(right);
    }
  });

  it('finished ignores everything except retake', () => {
    for (const e of [
      { type: 'choose', choice: 0 }, { type: 'edit', text: '1' }, { type: 'check', correct: true }, { type: 'retry' }, { type: 'next', total: 1 },
    ] as QuizEvent[]) expect(quizReducer(finished, e)).toBe(finished);
  });
});

describe('grading helpers', () => {
  const mcq = { id: 'a', type: 'mcq', correctIndex: 2 } as unknown as BenchQuestion;
  const num = { id: 'b', type: 'numeric', correctValue: 2.5, tolerance: 0.01 } as unknown as BenchQuestion;

  it('grades multiple choice by index', () => {
    expect(isAnswerCorrect(mcq, 2, '')).toBe(true);
    expect(isAnswerCorrect(mcq, 1, '')).toBe(false);
    expect(isAnswerCorrect(mcq, null, '')).toBe(false);
  });

  it('grades numeric answers within tolerance and accepts a decimal comma', () => {
    expect(isAnswerCorrect(num, null, '2,5')).toBe(true);
    expect(isAnswerCorrect(num, null, '2.505')).toBe(true);
    expect(isAnswerCorrect(num, null, '2.6')).toBe(false);
    expect(isAnswerCorrect(num, null, 'abc')).toBe(false);
  });

  it('canCheckDraft needs a choice or non-blank text', () => {
    expect(canCheckDraft(mcq, null, '')).toBe(false);
    expect(canCheckDraft(mcq, 0, '')).toBe(true);
    expect(canCheckDraft(num, null, '  ')).toBe(false);
    expect(canCheckDraft(num, null, '1')).toBe(true);
  });
});
