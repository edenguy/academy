/**
 * The feedback widget as an explicit state machine: two regions that run side by side.
 *
 *   panel   closed | open                      the dialog (the floating button is always there)
 *   send    idle | sending | sent | failed     the last submission, which outlives the panel:
 *                                              closing the dialog does not cancel a request
 *
 *   events  open, close
 *           edit(patch)       change the draft (type, message, email, file); legal in any state
 *           submit            Send was pressed
 *           succeeded         the request resolved with success
 *           failed            the request rejected or the server said no
 *           autoClose(n)      1.8 s after submission n succeeded: close the dialog and clear the draft
 *
 *   send transitions (anything not listed is ignored and returns the same state object)
 *
 *     idle ----submit----> sending
 *     sent ----submit----> sending     (Send stays enabled while the thank-you shows)
 *     failed --submit----> sending
 *     sending --succeeded-> sent
 *     sending --failed----> failed
 *     sent --autoClose(n)-> idle       only if n is still the current submission, and the
 *                                      panel closes and the draft resets with it
 *
 *   `submit` while sending is ignored, so a second request cannot start (before, only the
 *   disabled button prevented it). `autoClose` carries the submission number so the timer of an
 *   earlier success cannot close or wipe the form of a later one that is still in flight.
 */
export type FeedbackType = 'Question' | 'Idea' | 'Feature request' | 'Bug report';

export interface FeedbackDraft {
  type: FeedbackType;
  message: string;
  email: string;
  file: File | null;
}

export type SendState = { kind: 'idle' } | { kind: 'sending' } | { kind: 'sent' } | { kind: 'failed' };

export interface FeedbackState {
  panel: 'closed' | 'open';
  send: SendState;
  /** Number of submissions started so far; names the submission an `autoClose` belongs to. */
  submission: number;
  draft: FeedbackDraft;
}

export type FeedbackEvent =
  | { type: 'open' }
  | { type: 'close' }
  | { type: 'edit'; patch: Partial<FeedbackDraft> }
  | { type: 'submit' }
  | { type: 'succeeded' }
  | { type: 'failed' }
  | { type: 'autoClose'; submission: number };

export const EMPTY_DRAFT: FeedbackDraft = { type: 'Question', message: '', email: '', file: null };

export const initialFeedbackState: FeedbackState = {
  panel: 'closed',
  send: { kind: 'idle' },
  submission: 0,
  draft: EMPTY_DRAFT,
};

export function feedbackReducer(state: FeedbackState, event: FeedbackEvent): FeedbackState {
  switch (event.type) {
    case 'open':
      return state.panel === 'open' ? state : { ...state, panel: 'open' };
    case 'close':
      return state.panel === 'closed' ? state : { ...state, panel: 'closed' };
    case 'edit':
      return { ...state, draft: { ...state.draft, ...event.patch } };
    case 'submit':
      return state.send.kind === 'sending' ? state : { ...state, send: { kind: 'sending' }, submission: state.submission + 1 };
    case 'succeeded':
      return state.send.kind === 'sending' ? { ...state, send: { kind: 'sent' } } : state;
    case 'failed':
      return state.send.kind === 'sending' ? { ...state, send: { kind: 'failed' } } : state;
    case 'autoClose':
      return state.send.kind === 'sent' && event.submission === state.submission
        ? { ...state, panel: 'closed', send: { kind: 'idle' }, draft: EMPTY_DRAFT }
        : state;
  }
}
