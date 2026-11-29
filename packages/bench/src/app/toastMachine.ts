/**
 * The achievement toast as an explicit state machine.
 *
 *   states   waiting     saved progress has not loaded yet: whatever is in the store is not
 *                        news, so nothing is announced
 *            watching    `seen` is every id already known (loaded from storage or announced),
 *                        `queue` the ids still to show, head first
 *
 *   events   sync(hydrated, ids)   the store's hydration flag or achievements map changed
 *            dismiss               the head toast timed out or was closed
 *
 *   transitions (anything not listed is ignored and returns the same state object)
 *
 *     waiting  --sync, not hydrated--> waiting
 *     waiting  --sync, hydrated-----> watching   seen = ids, queue empty (returning visitors
 *                                                are not congratulated again)
 *     watching --sync, new ids------> watching   seen += new, queue += new
 *     watching --dismiss------------> watching   queue without its head
 *
 *   `seen` only grows. So if a learner resets their progress and earns an achievement again in
 *   the same session, it is not announced a second time. That is how the toast has always worked.
 */
export type ToastState =
  | { kind: 'waiting' }
  | { kind: 'watching'; seen: readonly string[]; queue: readonly string[] };

export type ToastEvent = { type: 'sync'; hydrated: boolean; ids: readonly string[] } | { type: 'dismiss' };

export const initialToastState: ToastState = { kind: 'waiting' };

export function toastReducer(state: ToastState, event: ToastEvent): ToastState {
  switch (state.kind) {
    case 'waiting':
      return event.type === 'sync' && event.hydrated ? { kind: 'watching', seen: event.ids, queue: [] } : state;
    case 'watching': {
      if (event.type === 'dismiss') return state.queue.length ? { ...state, queue: state.queue.slice(1) } : state;
      if (!event.hydrated) return state;
      const fresh = event.ids.filter((id) => !state.seen.includes(id));
      return fresh.length ? { kind: 'watching', seen: [...state.seen, ...fresh], queue: [...state.queue, ...fresh] } : state;
    }
  }
}

/** The id on screen, if any. */
export function currentToast(state: ToastState): string | undefined {
  return state.kind === 'watching' ? state.queue[0] : undefined;
}
