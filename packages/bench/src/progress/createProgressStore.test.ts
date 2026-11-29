import { describe, expect, it } from 'vitest';
import { createProgressStore, type StoreExtension } from './createProgressStore';

type Notes = { notes: Record<string, string> };
const IDS = ['first-lesson'] as const;
type Id = (typeof IDS)[number];

const notesExtension: StoreExtension<Notes> = {
  initial: { notes: {} },
  sanitise: (raw) => {
    const n = raw && typeof raw === 'object' ? (raw as { notes?: unknown }).notes : undefined;
    const out: Record<string, string> = {};
    if (n && typeof n === 'object') for (const [k, v] of Object.entries(n as Record<string, unknown>)) if (typeof v === 'string') out[k] = v;
    return { notes: out };
  },
  merge: (saved, current) => ({ notes: { ...saved.notes, ...current.notes } }),
};

const base = {
  themeKey: 'test:theme',
  readStoredLocale: () => 'he' as const,
  achievementIds: IDS,
  evaluateAchievements: (input: { lessonsCompleted: Record<string, number> }): Id[] =>
    Object.keys(input.lessonsCompleted).length > 0 ? ['first-lesson'] : [],
};

describe('createProgressStore without an extension', () => {
  const store = createProgressStore<Id>({ ...base, storageKey: 'test-plain:v1' });
  const opts = () => store.persist.getOptions();

  it('saves exactly the shared fields', () => {
    const saved = opts().partialize!(store.getState()) as object;
    expect(Object.keys(saved).sort()).toEqual(['achievements', 'attempts', 'lastVisited', 'lessonsCompleted', 'settings']);
  });

  it('migrates and merges as before, ignoring an unknown stored key', () => {
    const migrated = opts().migrate!({ lessonsCompleted: { a: 1 }, notes: { x: 'y' } }, 1) as Record<string, unknown>;
    expect(migrated.lessonsCompleted).toEqual({ a: 1 });
    expect('notes' in migrated).toBe(false);
    const merged = opts().merge!({ lessonsCompleted: { a: 1 } }, store.getState()) as unknown as Record<string, unknown>;
    expect('notes' in merged).toBe(false);
    expect(merged.lessonsCompleted).toEqual({ a: 1 });
  });

  it('resets progress', () => {
    store.getState().completeLesson('l1');
    expect(store.getState().achievements['first-lesson']).toBeTypeOf('number');
    store.getState().resetProgress();
    expect(store.getState().lessonsCompleted).toEqual({});
    expect(store.getState().lastVisited).toBeNull();
  });
});

describe('createProgressStore with an extension', () => {
  const store = createProgressStore<Id, Notes>({ ...base, storageKey: 'test-ext:v1', extension: notesExtension });
  const opts = () => store.persist.getOptions();

  it('starts from the extension initial value, at the top level of the state', () => {
    expect(store.getState().notes).toEqual({});
  });

  it('setExtension changes the extension keys only', () => {
    store.getState().setExtension({ notes: { l1: 'hello' } });
    expect(store.getState().notes).toEqual({ l1: 'hello' });
    expect(store.getState().lessonsCompleted).toEqual({});
  });

  it('puts the extension keys at the top level of the saved record', () => {
    const saved = opts().partialize!(store.getState()) as unknown as Record<string, unknown>;
    expect(saved.notes).toEqual({ l1: 'hello' });
    expect('extension' in saved).toBe(false);
    expect('setExtension' in saved).toBe(false);
  });

  it('migrate cleans the stored extension; a record without it gives the empty value', () => {
    const m = opts().migrate!({ lessonsCompleted: {}, notes: { a: 'x', b: 7 } }, 1) as Record<string, unknown>;
    expect(m.notes).toEqual({ a: 'x' });
    expect((opts().migrate!({}, 1) as Record<string, unknown>).notes).toEqual({});
    expect((opts().migrate!('junk', 1) as Record<string, unknown>).notes).toEqual({});
  });

  it('merge keeps in-memory entries and fills in the saved ones', () => {
    store.setState({ notes: { l1: 'memory' } });
    const merged = opts().merge!({ notes: { l1: 'saved', l2: 'saved2' } }, store.getState()) as unknown as Notes;
    expect(merged.notes).toEqual({ l1: 'memory', l2: 'saved2' });
    const first = opts().merge!(undefined, store.getState()) as unknown as Notes;
    expect(first.notes).toEqual({ l1: 'memory' });
  });

  it('round-trips through the real storage layer', async () => {
    store.setState({ notes: { l9: 'kept' }, lessonsCompleted: { l9: 5 } });
    await new Promise((r) => setTimeout(r, 20));
    const record = await opts().storage!.getItem(opts().name!);
    expect(record!.state).toMatchObject({ notes: { l9: 'kept' }, lessonsCompleted: { l9: 5 } });
    // What a later page load does: migrate the stored record, merge it into fresh in-memory state.
    const fresh = { ...store.getState(), notes: {}, lessonsCompleted: {} };
    const migrated = opts().migrate!(record!.state, 1);
    const merged = opts().merge!(migrated, fresh) as unknown as Notes & { lessonsCompleted: Record<string, number> };
    expect(merged.notes).toEqual({ l9: 'kept' });
    expect(merged.lessonsCompleted).toEqual({ l9: 5 });
  });

  it('resetProgress puts the extension back to its initial value', () => {
    store.setState({ notes: { l1: 'x' } });
    store.getState().resetProgress();
    expect(store.getState().notes).toEqual({});
  });
});
