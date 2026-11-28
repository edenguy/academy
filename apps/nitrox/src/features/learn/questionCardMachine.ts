import type { Answer, GradeResult } from '@/assessment/grade';
import type { Question } from '@/content/schema';

/**
 * One question card as an explicit state machine.
 *
 *   states   drafting   the learner is choosing or typing; nothing is graded yet
 *            graded     the verdict and explanation are on screen, the inputs are locked;
 *                       `showSteps` is the worked-solution toggle, which only exists here
 *
 *   events   choose(i)      pick a multiple-choice option
 *            type(text)     type a numeric answer
 *            pick(v)        pick true or false
 *            graded(result) Check was pressed and the answer was graded
 *            retry          "Try again" (only offered when the card is embedded in a lesson)
 *            toggleSteps    show or hide the worked solution
 *
 *   transitions (anything not listed is ignored and returns the same state object)
 *
 *     drafting --choose/type/pick--> drafting   draft updated
 *     drafting --graded------------> graded     draft kept, steps hidden
 *     graded   --toggleSteps-------> graded
 *     graded   --retry-------------> drafting   blank draft
 *
 * The draft holds one field per question type; only the one that matches the question is used
 * (see `draftAnswer`), which is how the card has always worked.
 */
export interface CardDraft {
  choice: number | null;
  numeric: string;
  bool: boolean | null;
}

export type CardState =
  | { kind: 'drafting'; draft: CardDraft }
  | { kind: 'graded'; draft: CardDraft; result: GradeResult; showSteps: boolean };

export type CardEvent =
  | { type: 'choose'; choice: number }
  | { type: 'type'; text: string }
  | { type: 'pick'; value: boolean }
  | { type: 'graded'; result: GradeResult }
  | { type: 'retry' }
  | { type: 'toggleSteps' };

export const EMPTY_CARD_DRAFT: CardDraft = { choice: null, numeric: '', bool: null };
export const initialCardState: CardState = { kind: 'drafting', draft: EMPTY_CARD_DRAFT };

export function cardReducer(state: CardState, event: CardEvent): CardState {
  switch (state.kind) {
    case 'drafting': {
      const d = state.draft;
      switch (event.type) {
        case 'choose':
          return { kind: 'drafting', draft: { ...d, choice: event.choice } };
        case 'type':
          return { kind: 'drafting', draft: { ...d, numeric: event.text } };
        case 'pick':
          return { kind: 'drafting', draft: { ...d, bool: event.value } };
        case 'graded':
          return { kind: 'graded', draft: d, result: event.result, showSteps: false };
        default:
          return state;
      }
    }
    case 'graded':
      switch (event.type) {
        case 'toggleSteps':
          return { ...state, showSteps: !state.showSteps };
        case 'retry':
          return initialCardState;
        default:
          return state;
      }
  }
}

/** The answer the draft stands for, or null while there is nothing to check. */
export function draftAnswer(question: Question, draft: CardDraft): Answer | null {
  if (question.type === 'multiple-choice') {
    return draft.choice === null ? null : { type: 'multiple-choice', optionIndex: draft.choice };
  }
  if (question.type === 'numeric') {
    return draft.numeric.trim() === '' ? null : { type: 'numeric', value: Number(draft.numeric.replace(',', '.')) };
  }
  return draft.bool === null ? null : { type: 'true-false', value: draft.bool };
}
