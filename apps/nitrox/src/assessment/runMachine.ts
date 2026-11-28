/**
 * A run through a list of questions (a chapter assessment, a practice quiz) as an explicit state
 * machine. One question card is on screen at a time; its verdict arrives, then "Next" moves on.
 *
 *   states   asking     question `i` is on screen, not yet answered (Next is disabled)
 *            answered   question `i` has a verdict (Next is enabled)
 *            done       the last Next was pressed; the summary shows
 *
 *   events   answered(correct)   the question card reported its verdict
 *            next(total)         "Next" / "Finish"
 *            restart             "Retake" on the summary (assessment only)
 *
 *   transitions (anything not listed is ignored and returns the same state object)
 *
 *     asking   --answered--> answered   results += correct
 *     answered --next------> asking     i + 1, unless that was the last question:
 *     answered --next------> done       i stays on the last question
 *     done     --restart---> asking     i = 0, results empty, run + 1 (the caller keys the
 *                                       question card by `run` so it remounts blank)
 *
 * `results[k]` is the verdict for question k, so it never has more entries than questions have
 * been answered. A run with no questions starts `done`.
 */
export interface RunFields {
  i: number;
  results: readonly boolean[];
  run: number;
}

export type RunState =
  | ({ kind: 'asking' } & RunFields)
  | ({ kind: 'answered' } & RunFields)
  | ({ kind: 'done' } & RunFields);

export type RunEvent = { type: 'answered'; correct: boolean } | { type: 'next'; total: number } | { type: 'restart' };

export function initialRunState(total: number): RunState {
  return { kind: total > 0 ? 'asking' : 'done', i: 0, results: [], run: 0 };
}

export function runReducer(state: RunState, event: RunEvent): RunState {
  switch (state.kind) {
    case 'asking':
      return event.type === 'answered' ? { ...state, kind: 'answered', results: [...state.results, event.correct] } : state;
    case 'answered':
      if (event.type !== 'next') return state;
      return state.i + 1 >= event.total ? { ...state, kind: 'done' } : { ...state, kind: 'asking', i: state.i + 1 };
    case 'done':
      return event.type === 'restart' ? { kind: 'asking', i: 0, results: [], run: state.run + 1 } : state;
  }
}

export const correctCount = (results: readonly boolean[]): number => results.filter(Boolean).length;
