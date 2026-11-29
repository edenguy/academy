import type { BenchQuestion } from '../content/types';

/**
 * The lesson quiz as an explicit state machine.
 *
 *   states      answering   no verdict on screen; the learner picks or types
 *               wrong       checked, incorrect (the draft is kept so they can adjust it)
 *               right       checked, correct
 *               finished    every question answered
 *
 *   events      choose(i)   pick a multiple-choice option
 *               edit(text)  type in the numeric field
 *               check(ok)   the learner pressed Check; `ok` is the grade (see `isAnswerCorrect`)
 *               retry       "Try again" after a wrong answer
 *               next(total) "Next" after a right answer
 *               retake      "Retake" on the finished card
 *
 *   transitions (anything not listed is ignored and returns the same state object)
 *
 *     answering --choose/edit--> answering
 *     answering --check ok-----> right
 *     answering --check wrong--> wrong        (wiggle + 1)
 *     wrong     --choose/edit--> answering    (a changed answer is unchecked)
 *     wrong     --retry--------> answering    (draft kept)
 *     right     --edit---------> answering    (the numeric field stays enabled when right; this
 *                                              is how the quiz has always behaved, so editing a
 *                                              correct answer and re-checking records a second
 *                                              attempt. `choose` is ignored: options lock.)
 *     right     --next---------> answering    (next question, empty draft) or finished
 *     finished  --retake-------> answering    (question 0, empty draft)
 *
 * `wiggle` only ever grows; the UI uses it as a React key to replay the wrong-answer animation.
 */
export interface QuizDraft {
  index: number;
  choice: number | null;
  text: string;
  wiggle: number;
}

export type QuizState =
  | ({ kind: 'answering' } & QuizDraft)
  | ({ kind: 'wrong' } & QuizDraft)
  | ({ kind: 'right' } & QuizDraft)
  | { kind: 'finished'; wiggle: number };

export type QuizEvent =
  | { type: 'choose'; choice: number }
  | { type: 'edit'; text: string }
  | { type: 'check'; correct: boolean }
  | { type: 'retry' }
  | { type: 'next'; total: number }
  | { type: 'retake' };

/** The state a quiz opens in. An empty quiz is already finished. */
export function initialQuizState(total: number): QuizState {
  return total <= 0 ? { kind: 'finished', wiggle: 0 } : { kind: 'answering', index: 0, choice: null, text: '', wiggle: 0 };
}

export function quizReducer(state: QuizState, event: QuizEvent): QuizState {
  switch (state.kind) {
    case 'answering':
      switch (event.type) {
        case 'choose':
          return { ...state, choice: event.choice };
        case 'edit':
          return { ...state, text: event.text };
        case 'check':
          return event.correct
            ? { ...state, kind: 'right' }
            : { ...state, kind: 'wrong', wiggle: state.wiggle + 1 };
        default:
          return state;
      }
    case 'wrong':
      switch (event.type) {
        case 'choose':
          return { ...state, kind: 'answering', choice: event.choice };
        case 'edit':
          return { ...state, kind: 'answering', text: event.text };
        case 'retry':
          return { ...state, kind: 'answering' };
        default:
          return state;
      }
    case 'right':
      switch (event.type) {
        case 'edit':
          return { ...state, kind: 'answering', text: event.text };
        case 'next': {
          const index = state.index + 1;
          return index >= event.total
            ? { kind: 'finished', wiggle: state.wiggle }
            : { kind: 'answering', index, choice: null, text: '', wiggle: state.wiggle };
        }
        default:
          return state;
      }
    case 'finished':
      return event.type === 'retake' ? { kind: 'answering', index: 0, choice: null, text: '', wiggle: state.wiggle } : state;
  }
}

/** Grades a draft against a question. Numeric answers accept a decimal comma. */
export function isAnswerCorrect(q: BenchQuestion, choice: number | null, text: string): boolean {
  return q.type === 'mcq'
    ? choice === q.correctIndex
    : Math.abs(Number.parseFloat(text.replace(',', '.')) - q.correctValue) <= q.tolerance;
}

/** Whether there is something to check. */
export function canCheckDraft(q: BenchQuestion, choice: number | null, text: string): boolean {
  return q.type === 'mcq' ? choice !== null : text.trim() !== '';
}
