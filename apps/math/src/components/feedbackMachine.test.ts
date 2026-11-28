import { describe, expect, it } from 'vitest';
import { EMPTY_DRAFT, feedbackReducer, initialFeedbackState, type FeedbackEvent, type FeedbackState } from './feedbackMachine';

const run = (s: FeedbackState, ...events: FeedbackEvent[]) => events.reduce(feedbackReducer, s);
const opened = run(initialFeedbackState, { type: 'open' });
const sending = run(opened, { type: 'edit', patch: { message: 'hi' } }, { type: 'submit' });
const sent = run(sending, { type: 'succeeded' });
const failed = run(sending, { type: 'failed' });

describe('legal transitions', () => {
  it('starts closed and idle', () => {
    expect(initialFeedbackState).toMatchObject({ panel: 'closed', send: { kind: 'idle' }, submission: 0 });
  });

  it('opens and closes the panel without touching the send state', () => {
    expect(opened.panel).toBe('open');
    expect(feedbackReducer(opened, { type: 'close' }).panel).toBe('closed');
    expect(feedbackReducer(sending, { type: 'close' })).toMatchObject({ panel: 'closed', send: { kind: 'sending' } });
    expect(feedbackReducer(failed, { type: 'close' })).toMatchObject({ panel: 'closed', send: { kind: 'failed' } });
  });

  it('edits merge into the draft in any state, including while sending', () => {
    const s = run(sending, { type: 'edit', patch: { email: 'a@b.c', type: 'Idea' } });
    expect(s.draft).toMatchObject({ message: 'hi', email: 'a@b.c', type: 'Idea' });
    expect(s.send.kind).toBe('sending');
  });

  it('idle, sent and failed can all submit; each submit counts', () => {
    expect(sending.send.kind).toBe('sending');
    expect(sending.submission).toBe(1);
    expect(feedbackReducer(sent, { type: 'submit' })).toMatchObject({ send: { kind: 'sending' }, submission: 2 });
    expect(feedbackReducer(failed, { type: 'submit' })).toMatchObject({ send: { kind: 'sending' }, submission: 2 });
  });

  it('sending resolves to sent or failed', () => {
    expect(sent.send.kind).toBe('sent');
    expect(failed.send.kind).toBe('failed');
  });

  it('autoClose of the current submission closes the panel, clears the draft and goes idle', () => {
    const s = feedbackReducer(sent, { type: 'autoClose', submission: 1 });
    expect(s).toMatchObject({ panel: 'closed', send: { kind: 'idle' }, draft: EMPTY_DRAFT, submission: 1 });
  });

  it('keeps the draft after a failure so it can be retried', () => {
    expect(failed.draft.message).toBe('hi');
  });

  it('a full happy path with the panel closed mid-request', () => {
    const s = run(
      initialFeedbackState,
      { type: 'open' }, { type: 'edit', patch: { message: 'x' } }, { type: 'submit' }, { type: 'close' },
      { type: 'succeeded' }, { type: 'autoClose', submission: 1 },
    );
    expect(s).toMatchObject({ panel: 'closed', send: { kind: 'idle' }, draft: EMPTY_DRAFT });
  });
});

describe('illegal events are ignored (same object back)', () => {
  it('open when open, close when closed', () => {
    expect(feedbackReducer(opened, { type: 'open' })).toBe(opened);
    expect(feedbackReducer(initialFeedbackState, { type: 'close' })).toBe(initialFeedbackState);
  });

  it('submit while sending does not start a second request', () => {
    expect(feedbackReducer(sending, { type: 'submit' })).toBe(sending);
  });

  it('succeeded and failed are only legal while sending', () => {
    for (const s of [initialFeedbackState, opened, sent, failed]) {
      expect(feedbackReducer(s, { type: 'succeeded' })).toBe(s);
      expect(feedbackReducer(s, { type: 'failed' })).toBe(s);
    }
  });

  it('autoClose is only legal while sent', () => {
    for (const s of [initialFeedbackState, opened, sending, failed]) expect(feedbackReducer(s, { type: 'autoClose', submission: s.submission })).toBe(s);
  });

  it('a stale autoClose cannot close or wipe a later submission', () => {
    // submission 1 succeeded; Send pressed again while the thank-you shows; the first timer then fires.
    const second = feedbackReducer(sent, { type: 'submit' });
    expect(feedbackReducer(second, { type: 'autoClose', submission: 1 })).toBe(second);
    // even if submission 2 has already succeeded, timer 1 is still stale
    const secondSent = feedbackReducer(second, { type: 'succeeded' });
    expect(feedbackReducer(secondSent, { type: 'autoClose', submission: 1 })).toBe(secondSent);
    expect(feedbackReducer(secondSent, { type: 'autoClose', submission: 2 }).send.kind).toBe('idle');
  });
});
