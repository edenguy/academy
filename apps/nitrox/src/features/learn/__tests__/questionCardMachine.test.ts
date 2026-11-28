import { describe, expect, it } from 'vitest';
import type { Question } from '@/content/schema';
import { cardReducer, draftAnswer, EMPTY_CARD_DRAFT, initialCardState, type CardEvent, type CardState } from '../questionCardMachine';

const run = (s: CardState, ...events: CardEvent[]) => events.reduce(cardReducer, s);
const wrong = { correct: false, misconceptionIndex: 1 };
const right = { correct: true };

describe('legal transitions', () => {
  it('starts drafting with an empty draft', () => {
    expect(initialCardState).toEqual({ kind: 'drafting', draft: EMPTY_CARD_DRAFT });
  });

  it('drafting: choose, type and pick fill their own field', () => {
    const s = run(initialCardState, { type: 'choose', choice: 2 }, { type: 'type', text: '4,5' }, { type: 'pick', value: false });
    expect(s).toEqual({ kind: 'drafting', draft: { choice: 2, numeric: '4,5', bool: false } });
  });

  it('drafting -> graded keeps the draft and hides the steps', () => {
    const s = run(initialCardState, { type: 'choose', choice: 1 }, { type: 'graded', result: wrong });
    expect(s).toEqual({ kind: 'graded', draft: { ...EMPTY_CARD_DRAFT, choice: 1 }, result: wrong, showSteps: false });
  });

  it('graded: toggleSteps flips showSteps', () => {
    const graded = run(initialCardState, { type: 'graded', result: right });
    const open = cardReducer(graded, { type: 'toggleSteps' });
    expect(open).toMatchObject({ kind: 'graded', showSteps: true });
    expect(cardReducer(open, { type: 'toggleSteps' })).toMatchObject({ showSteps: false });
  });

  it('graded -> drafting on retry clears the draft and the steps', () => {
    const s = run(initialCardState, { type: 'type', text: '9' }, { type: 'graded', result: wrong }, { type: 'toggleSteps' }, { type: 'retry' });
    expect(s).toEqual(initialCardState);
  });
});

describe('illegal events are ignored (same object back)', () => {
  const graded = run(initialCardState, { type: 'choose', choice: 0 }, { type: 'graded', result: right });

  it('drafting ignores retry and toggleSteps (the toggle only exists once graded)', () => {
    expect(cardReducer(initialCardState, { type: 'retry' })).toBe(initialCardState);
    expect(cardReducer(initialCardState, { type: 'toggleSteps' })).toBe(initialCardState);
  });

  it('graded locks the inputs and refuses a second grading', () => {
    for (const e of [
      { type: 'choose', choice: 3 }, { type: 'type', text: '1' }, { type: 'pick', value: true }, { type: 'graded', result: wrong },
    ] as CardEvent[]) expect(cardReducer(graded, e)).toBe(graded);
  });
});

describe('draftAnswer', () => {
  const mc = { type: 'multiple-choice' } as unknown as Question;
  const num = { type: 'numeric' } as unknown as Question;
  const tf = { type: 'true-false' } as unknown as Question;

  it('is null until the field that matches the question type is filled', () => {
    expect(draftAnswer(mc, { ...EMPTY_CARD_DRAFT, numeric: '3', bool: true })).toBeNull();
    expect(draftAnswer(num, { ...EMPTY_CARD_DRAFT, choice: 1 })).toBeNull();
    expect(draftAnswer(num, { ...EMPTY_CARD_DRAFT, numeric: '   ' })).toBeNull();
    expect(draftAnswer(tf, { ...EMPTY_CARD_DRAFT, choice: 1 })).toBeNull();
  });

  it('builds the typed answer, accepting a decimal comma', () => {
    expect(draftAnswer(mc, { ...EMPTY_CARD_DRAFT, choice: 0 })).toEqual({ type: 'multiple-choice', optionIndex: 0 });
    expect(draftAnswer(num, { ...EMPTY_CARD_DRAFT, numeric: '1,5' })).toEqual({ type: 'numeric', value: 1.5 });
    expect(draftAnswer(tf, { ...EMPTY_CARD_DRAFT, bool: false })).toEqual({ type: 'true-false', value: false });
  });
});
